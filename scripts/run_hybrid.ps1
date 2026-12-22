# Hybrid question set (36 questions: one machine quantity + one handbook rule). Run AFTER the other sets.
#
#  Main configuration (raw prompt, 40 tokens) -> experiments/results/machine_benchmark_hybrid
#  Chat-template arm (128 tokens)             -> experiments/results_chat/machine_benchmark_hybrid
#  All eight modes (TOOL is run once, it does not use an LLM). Nothing in the system is changed for this set.
#
# Usage (repo root, venv active, CUDA DLL PATH set in this window, index built):
#     powershell -ExecutionPolicy Bypass -File scripts/run_hybrid.ps1
# Safe to stop and restart.

$ErrorActionPreference = "Stop"
python -c "import llama_cpp"
if ($LASTEXITCODE -ne 0) {
    throw "llama_cpp cannot be loaded: activate the .venv and put the CUDA bin folder on PATH in this window, then retry."
}
$models = [ordered]@{
    "hermes-3-8b"  = "models/Hermes-3-Llama-3.1-8B-Q4_K_M.gguf"
    "qwen2.5-7b"   = "models/Qwen2.5-7B-Instruct-Q4_K_M.gguf"
    "mistral-7b"   = "models/Mistral-7B-Instruct-v0.3-Q4_K_M.gguf"
    "gemma-2-9b"   = "models/gemma-2-9b-it-Q4_K_M.gguf"
}
$hybrid = "experiments/datasets/machine_benchmark_hybrid.json"
$llmModes = @("LLM", "RAG", "PROPOSED", "DATA", "NO_VALIDATOR", "NO_HANDBOOK", "NEITHER")

Remove-Item Env:ERAG_CHAT_TEMPLATE -ErrorAction SilentlyContinue
Remove-Item Env:ERAG_MAX_TOKENS -ErrorAction SilentlyContinue
Remove-Item Env:ERAG_RESULTS_DIR -ErrorAction SilentlyContinue
python -m experiments.run_machine_benchmark --dataset $hybrid --modes TOOL

foreach ($name in $models.Keys) {
    $path = $models[$name]
    if (-not (Test-Path $path)) { Write-Warning "Skipping ${name}: ${path} not found"; continue }
    $env:ERAG_MODEL_PATH = $path
    $env:ERAG_MODEL_NAME = $name

    Write-Host "=== $name : raw prompt, 40 tokens ==="
    Remove-Item Env:ERAG_CHAT_TEMPLATE -ErrorAction SilentlyContinue
    Remove-Item Env:ERAG_MAX_TOKENS -ErrorAction SilentlyContinue
    Remove-Item Env:ERAG_RESULTS_DIR -ErrorAction SilentlyContinue
    python -m experiments.run_machine_benchmark --dataset $hybrid --modes @llmModes

    Write-Host "=== $name : chat template, 128 tokens ==="
    $env:ERAG_CHAT_TEMPLATE = "1"
    $env:ERAG_MAX_TOKENS = "128"
    $env:ERAG_RESULTS_DIR = (Resolve-Path experiments).Path + "\results_chat"
    python -m experiments.run_machine_benchmark --dataset $hybrid --modes @llmModes
}

Remove-Item Env:ERAG_CHAT_TEMPLATE -ErrorAction SilentlyContinue
Remove-Item Env:ERAG_MAX_TOKENS -ErrorAction SilentlyContinue
Remove-Item Env:ERAG_RESULTS_DIR -ErrorAction SilentlyContinue
Write-Host "Done. Results in experiments/results/machine_benchmark_hybrid/ and experiments/results_chat/machine_benchmark_hybrid/."
