# Runs the full benchmark (main modes + ablations) for several GGUF models, one after another.
# Usage (from the repository root, with the virtual environment active):
#     powershell -ExecutionPolicy Bypass -File scripts/run_models.ps1
# Each model writes experiments/results/machine_results_<name>.csv. The runner resumes
# interrupted runs, so the script can be stopped and started again safely.

$ErrorActionPreference = "Stop"

# name (used in the CSV)  ->  file inside models/
$models = [ordered]@{
    "qwen2.5-7b"  = "models/Qwen2.5-7B-Instruct-Q4_K_M.gguf"
    "mistral-7b"  = "models/Mistral-7B-Instruct-v0.3-Q4_K_M.gguf"
    "gemma-2-9b"  = "models/gemma-2-9b-it-Q4_K_M.gguf"
}
$modes = @("LLM", "RAG", "PROPOSED", "DATA", "NO_VALIDATOR", "NO_HANDBOOK")

foreach ($name in $models.Keys) {
    $path = $models[$name]
    if (-not (Test-Path $path)) {
        Write-Warning "Skipping ${name}: ${path} not found"
        continue
    }
    Write-Host "=== $name ($path) ==="
    $env:ERAG_MODEL_PATH = $path
    $env:ERAG_MODEL_NAME = $name
    python -m experiments.run_machine_benchmark --modes @modes
}

# TOOL needs no LLM (same for every model); the default Llama results are already stored.
python -m experiments.evaluate_machine_benchmark
Write-Host "Done. Tables in experiments/results/machine_tables/"
