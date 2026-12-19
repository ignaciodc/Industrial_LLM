# Re-runs, for the 4 models, every mode that reads the handbook text (RAG, PROPOSED, NO_VALIDATOR)
# on the three question sets (107 dev, 75 free, 30 handbook), and the handbook-free modes on the
# handbook set. Needed once, because index/chunks2.jsonl changed (platform name removed).
# Modes that do not read the handbook (LLM, DATA, NO_HANDBOOK, TOOL) are deterministic and unchanged.
#
# Usage (repo root, venv active, CUDA DLL PATH already set in this window):
#     powershell -ExecutionPolicy Bypass -File scripts/rerun_after_handbook_fix.ps1
# Safe to stop and restart: the runner resumes.

$ErrorActionPreference = "Stop"
$models = [ordered]@{
    "llama-3.1-8b" = "models/llama-3.1-8b.gguf"
    "qwen2.5-7b"   = "models/Qwen2.5-7B-Instruct-Q4_K_M.gguf"
    "mistral-7b"   = "models/Mistral-7B-Instruct-v0.3-Q4_K_M.gguf"
    "gemma-2-9b"   = "models/gemma-2-9b-it-Q4_K_M.gguf"
}
$stale = @("RAG", "PROPOSED", "NO_VALIDATOR")
$all   = @("LLM", "RAG", "PROPOSED", "DATA", "NO_VALIDATOR", "NO_HANDBOOK")

# 1) Drop the stale rows (backup of the old CSVs first), so the runner recomputes only those.
$backup = "experiments/results_before_handbook_fix"
New-Item -ItemType Directory -Force $backup | Out-Null
foreach ($f in (Get-ChildItem experiments/results -Recurse -Filter "machine_results_*.csv" |
                Where-Object { $_.Name -notlike "*none*" })) {
    $dest = Join-Path $backup ($f.FullName.Substring((Resolve-Path experiments/results).Path.Length).TrimStart('\') -replace '\\', '__')
    Copy-Item $f.FullName $dest -Force
    python -c "import pandas as pd,sys; p=sys.argv[1]; d=pd.read_csv(p); d=d[~d['mode'].isin(['RAG','PROPOSED','NO_VALIDATOR'])]; d.to_csv(p,index=False); print(p, len(d), 'rows kept')" $f.FullName
}

# 2) Re-run.
foreach ($name in $models.Keys) {
    $path = $models[$name]
    if (-not (Test-Path $path)) { Write-Warning "Skipping ${name}: ${path} not found"; continue }
    Write-Host "=== $name ==="
    $env:ERAG_MODEL_PATH = $path
    $env:ERAG_MODEL_NAME = $name
    python -m experiments.run_machine_benchmark --modes @stale
    python -m experiments.run_machine_benchmark --dataset experiments/datasets/machine_benchmark_free.json --modes @stale
    python -m experiments.run_machine_benchmark --dataset experiments/datasets/machine_benchmark_manual.json --modes @all
}

python -m experiments.evaluate_machine_benchmark
python -m experiments.evaluate_machine_benchmark --dataset experiments/datasets/machine_benchmark_free.json
python -m experiments.evaluate_machine_benchmark --dataset experiments/datasets/machine_benchmark_manual.json
Write-Host "Done."
