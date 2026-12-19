# Full, order-independent run: 4 models x 6 modes x 3 question sets (+ TOOL once per set).
# Needed after agent/llm_interface.py started resetting the llama.cpp state before every call.
#
# Usage (repo root, venv active, CUDA DLL PATH set in this window, index rebuilt):
#     python RAG/build_index.py
#     powershell -ExecutionPolicy Bypass -File scripts/run_all.ps1
# Safe to stop and restart: the runner resumes.

$ErrorActionPreference = "Stop"
$models = [ordered]@{
    "hermes-3-8b"  = "models/Hermes-3-Llama-3.1-8B-Q4_K_M.gguf"
    "qwen2.5-7b"   = "models/Qwen2.5-7B-Instruct-Q4_K_M.gguf"
    "mistral-7b"   = "models/Mistral-7B-Instruct-v0.3-Q4_K_M.gguf"
    "gemma-2-9b"   = "models/gemma-2-9b-it-Q4_K_M.gguf"
}
$all  = @("LLM", "RAG", "PROPOSED", "DATA", "NO_VALIDATOR", "NO_HANDBOOK")
$sets = @{
    "free"   = "experiments/datasets/machine_benchmark_free.json"
    "manual" = "experiments/datasets/machine_benchmark_manual.json"
}

# Keep the previous results (LLM modes only; TOOL rows are model independent and unchanged).
$backup = "experiments/results_before_reset"
New-Item -ItemType Directory -Force $backup | Out-Null
Get-ChildItem experiments/results -Recurse -Filter "machine_results_*.csv" |
    Where-Object { $_.Name -notlike "*none*" } | ForEach-Object {
        $dest = Join-Path $backup ($_.FullName.Substring((Resolve-Path experiments/results).Path.Length).TrimStart('\') -replace '\\', '__')
        Copy-Item $_.FullName $dest -Force
        # Keep only the TOOL rows of the dev-set Llama file (they live there); delete the rest
        if ($_.FullName -like "*machine_results_hermes-3-8b.csv" -and $_.DirectoryName -eq (Resolve-Path experiments/results).Path) {
            python -c "import pandas as pd,sys; p=sys.argv[1]; d=pd.read_csv(p); d[d['mode']=='TOOL'].to_csv(p,index=False)" $_.FullName
        } else {
            Remove-Item $_.FullName
        }
    }

foreach ($name in $models.Keys) {
    $path = $models[$name]
    if (-not (Test-Path $path)) { Write-Warning "Skipping ${name}: ${path} not found"; continue }
    Write-Host "=== $name ==="
    $env:ERAG_MODEL_PATH = $path
    $env:ERAG_MODEL_NAME = $name
    # dev set: default dataset (results go to experiments/results); the others via --dataset
    python -m experiments.run_machine_benchmark --modes @all
    python -m experiments.run_machine_benchmark --dataset $sets["free"] --modes @all
    python -m experiments.run_machine_benchmark --dataset $sets["manual"] --modes @all
}

python -m experiments.analyze_multimodel
Write-Host "Done. Tables in experiments/results/analysis/"
