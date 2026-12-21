# Two additional analyses requested after review (run AFTER scripts/run_all.ps1; the runner resumes):
#
#  A) NEITHER mode on the main (raw-prompt) configuration: the PROPOSED prompt template with neither the
#     hypothesis annotation nor the handbook, so that the evidence / validator / handbook contrasts can be
#     made within one template. Results are appended to experiments/results (same files as the main run).
#
#  B) Chat-template arm: the same prompts wrapped as one user message in each model's own chat template
#     (stored in its GGUF file), with up to 128 generated tokens instead of 40. All seven modes, three sets.
#     Results go to experiments/results_chat and are analysed separately.
#
# Usage (repo root, venv active, CUDA DLL PATH set in this window, index built):
#     powershell -ExecutionPolicy Bypass -File scripts/run_ablation_and_chat.ps1
# Safe to stop and restart.

$ErrorActionPreference = "Stop"

# Fail fast (instead of failing every run) if llama-cpp-python cannot be loaded, e.g. because the
# CUDA DLL directory is not on PATH in this PowerShell window.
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
$sets = @{
    "free"   = "experiments/datasets/machine_benchmark_free.json"
    "manual" = "experiments/datasets/machine_benchmark_manual.json"
}
$all7 = @("LLM", "RAG", "PROPOSED", "DATA", "NO_VALIDATOR", "NO_HANDBOOK", "NEITHER")

foreach ($name in $models.Keys) {
    $path = $models[$name]
    if (-not (Test-Path $path)) { Write-Warning "Skipping ${name}: ${path} not found"; continue }
    $env:ERAG_MODEL_PATH = $path
    $env:ERAG_MODEL_NAME = $name

    Write-Host "=== A) $name : NEITHER (raw prompt, 40 tokens) ==="
    Remove-Item Env:ERAG_CHAT_TEMPLATE -ErrorAction SilentlyContinue
    Remove-Item Env:ERAG_MAX_TOKENS -ErrorAction SilentlyContinue
    Remove-Item Env:ERAG_RESULTS_DIR -ErrorAction SilentlyContinue
    python -m experiments.run_machine_benchmark --modes NEITHER
    python -m experiments.run_machine_benchmark --dataset $sets["free"] --modes NEITHER
    python -m experiments.run_machine_benchmark --dataset $sets["manual"] --modes NEITHER

    Write-Host "=== B) $name : chat template, 128 tokens ==="
    $env:ERAG_CHAT_TEMPLATE = "1"
    $env:ERAG_MAX_TOKENS = "128"
    $env:ERAG_RESULTS_DIR = (Resolve-Path experiments).Path + "\results_chat"
    python -m experiments.run_machine_benchmark --modes @all7
    python -m experiments.run_machine_benchmark --dataset $sets["free"] --modes @all7
    python -m experiments.run_machine_benchmark --dataset $sets["manual"] --modes @all7
}

Remove-Item Env:ERAG_CHAT_TEMPLATE -ErrorAction SilentlyContinue
Remove-Item Env:ERAG_MAX_TOKENS -ErrorAction SilentlyContinue
Remove-Item Env:ERAG_RESULTS_DIR -ErrorAction SilentlyContinue

# Analyses: main configuration (now with NEITHER) and chat-template arm
python -m experiments.analyze_multimodel
python -m experiments.analyze_multimodel --dev experiments/results_chat --free experiments/results_chat/machine_benchmark_free --manual experiments/results_chat/machine_benchmark_manual --out experiments/results_chat/analysis
Write-Host "Done. Tables in experiments/results/analysis/ and experiments/results_chat/analysis/"
