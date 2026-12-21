### Accuracy, dev set

| model | mode | n | correct_% | ci95 | wrong_% | abstain_% | unparsed_% |
|---|---|---|---|---|---|---|---|
| gemma-2-9b | DATA | 107 | 90.7 | [83.6, 94.8] | 9.3 | 0.0 | 0.0 |
| gemma-2-9b | LLM | 107 | 7.5 | [3.8, 14.1] | 21.5 | 71.0 | 0.0 |
| gemma-2-9b | NEITHER | 107 | 91.6 | [84.8, 95.5] | 8.4 | 0.0 | 0.0 |
| gemma-2-9b | NO_HANDBOOK | 107 | 96.3 | [90.8, 98.5] | 2.8 | 0.0 | 0.9 |
| gemma-2-9b | NO_VALIDATOR | 107 | 91.6 | [84.8, 95.5] | 6.5 | 0.0 | 1.9 |
| gemma-2-9b | PROPOSED | 107 | 97.2 | [92.1, 99.0] | 2.8 | 0.0 | 0.0 |
| gemma-2-9b | RAG | 107 | 33.6 | [25.4, 43.0] | 12.1 | 0.0 | 54.2 |
| hermes-3-8b | DATA | 107 | 69.2 | [59.9, 77.1] | 29.0 | 0.0 | 1.9 |
| hermes-3-8b | LLM | 107 | 29.9 | [22.1, 39.2] | 51.4 | 10.3 | 8.4 |
| hermes-3-8b | NEITHER | 107 | 74.8 | [65.8, 82.0] | 25.2 | 0.0 | 0.0 |
| hermes-3-8b | NO_HANDBOOK | 107 | 79.4 | [70.8, 86.0] | 19.6 | 0.0 | 0.9 |
| hermes-3-8b | NO_VALIDATOR | 107 | 74.8 | [65.8, 82.0] | 25.2 | 0.0 | 0.0 |
| hermes-3-8b | PROPOSED | 107 | 80.4 | [71.9, 86.8] | 19.6 | 0.0 | 0.0 |
| hermes-3-8b | RAG | 107 | 34.6 | [26.2, 44.0] | 26.2 | 29.0 | 10.3 |
| mistral-7b | DATA | 107 | 69.2 | [59.9, 77.1] | 30.8 | 0.0 | 0.0 |
| mistral-7b | LLM | 107 | 10.3 | [5.8, 17.5] | 60.7 | 6.5 | 22.4 |
| mistral-7b | NEITHER | 107 | 63.6 | [54.1, 72.1] | 36.4 | 0.0 | 0.0 |
| mistral-7b | NO_HANDBOOK | 107 | 91.6 | [84.8, 95.5] | 8.4 | 0.0 | 0.0 |
| mistral-7b | NO_VALIDATOR | 107 | 60.7 | [51.3, 69.5] | 39.3 | 0.0 | 0.0 |
| mistral-7b | PROPOSED | 107 | 86.0 | [78.2, 91.3] | 14.0 | 0.0 | 0.0 |
| mistral-7b | RAG | 107 | 15.9 | [10.2, 24.0] | 39.3 | 0.0 | 44.9 |
| qwen2.5-7b | DATA | 107 | 92.5 | [85.9, 96.2] | 7.5 | 0.0 | 0.0 |
| qwen2.5-7b | LLM | 107 | 37.4 | [28.8, 46.8] | 16.8 | 35.5 | 10.3 |
| qwen2.5-7b | NEITHER | 107 | 91.6 | [84.8, 95.5] | 8.4 | 0.0 | 0.0 |
| qwen2.5-7b | NO_HANDBOOK | 107 | 92.5 | [85.9, 96.2] | 7.5 | 0.0 | 0.0 |
| qwen2.5-7b | NO_VALIDATOR | 107 | 87.9 | [80.3, 92.8] | 12.1 | 0.0 | 0.0 |
| qwen2.5-7b | PROPOSED | 107 | 89.7 | [82.5, 94.2] | 9.3 | 0.0 | 0.9 |
| qwen2.5-7b | RAG | 107 | 44.9 | [35.8, 54.3] | 15.0 | 0.0 | 40.2 |

### Paired tests PROPOSED vs other modes, dev set

| model | contrast | n_pairs | only_PROPOSED | only_DATA | p_exact_mcnemar | only_LLM | only_NEITHER | only_NO_HANDBOOK | only_NO_VALIDATOR | only_RAG | bonferroni_threshold | significant_after_bonferroni |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma-2-9b | PROPOSED vs DATA | 107 | 7 | 0.0 | 0.0156 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs DATA | 107 | 16 | 4.0 | 0.0118 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs DATA | 107 | 23 | 5.0 | 0.000912 | nan | nan | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs DATA | 107 | 3 | 6.0 | 0.508 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs LLM | 107 | 97 | nan | 6.25e-28 | 1.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs LLM | 107 | 54 | nan | 1.11e-16 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs LLM | 107 | 81 | nan | 8.27e-25 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs LLM | 107 | 56 | nan | 2.78e-17 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| gemma-2-9b | PROPOSED vs NEITHER | 107 | 6 | nan | 0.0312 | nan | 0.0 | nan | nan | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NEITHER | 107 | 7 | nan | 0.0703 | nan | 1.0 | nan | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NEITHER | 107 | 24 | nan | 1.19e-07 | nan | 0.0 | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs NEITHER | 107 | 2 | nan | 0.688 | nan | 4.0 | nan | nan | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs NO_HANDBOOK | 107 | 1 | nan | 1.0 | nan | nan | 0.0 | nan | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NO_HANDBOOK | 107 | 3 | nan | 1.0 | nan | nan | 2.0 | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NO_HANDBOOK | 107 | 1 | nan | 0.0703 | nan | nan | 7.0 | nan | nan | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 107 | 0 | nan | 0.25 | nan | nan | 3.0 | nan | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs NO_VALIDATOR | 107 | 6 | nan | 0.0312 | nan | nan | nan | 0.0 | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NO_VALIDATOR | 107 | 7 | nan | 0.0703 | nan | nan | nan | 1.0 | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NO_VALIDATOR | 107 | 28 | nan | 1.12e-07 | nan | nan | nan | 1.0 | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs NO_VALIDATOR | 107 | 4 | nan | 0.688 | nan | nan | nan | 2.0 | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs RAG | 107 | 68 | nan | 6.78e-21 | nan | nan | nan | nan | 0.0 | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs RAG | 107 | 51 | nan | 3.18e-13 | nan | nan | nan | nan | 2.0 | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs RAG | 107 | 77 | nan | 1.05e-20 | nan | nan | nan | nan | 2.0 | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs RAG | 107 | 52 | nan | 1.1e-11 | nan | nan | nan | nan | 4.0 | 0.0020833333333333333 | True |

### Accuracy, free set

| model | mode | n | correct_% | ci95 | wrong_% | abstain_% | unparsed_% |
|---|---|---|---|---|---|---|---|
| gemma-2-9b | DATA | 75 | 73.3 | [62.4, 82.0] | 12.0 | 13.3 | 1.3 |
| gemma-2-9b | LLM | 75 | 10.7 | [5.5, 19.7] | 13.3 | 62.7 | 13.3 |
| gemma-2-9b | NEITHER | 75 | 77.3 | [66.7, 85.3] | 13.3 | 8.0 | 1.3 |
| gemma-2-9b | NO_HANDBOOK | 75 | 78.7 | [68.1, 86.4] | 16.0 | 5.3 | 0.0 |
| gemma-2-9b | NO_VALIDATOR | 75 | 80.0 | [69.6, 87.5] | 9.3 | 9.3 | 1.3 |
| gemma-2-9b | PROPOSED | 75 | 80.0 | [69.6, 87.5] | 10.7 | 8.0 | 1.3 |
| gemma-2-9b | RAG | 75 | 22.7 | [14.7, 33.3] | 20.0 | 4.0 | 53.3 |
| hermes-3-8b | DATA | 75 | 60.0 | [48.7, 70.3] | 22.7 | 12.0 | 5.3 |
| hermes-3-8b | LLM | 75 | 16.0 | [9.4, 25.9] | 50.7 | 10.7 | 22.7 |
| hermes-3-8b | NEITHER | 75 | 57.3 | [46.1, 67.9] | 24.0 | 9.3 | 9.3 |
| hermes-3-8b | NO_HANDBOOK | 75 | 53.3 | [42.2, 64.2] | 24.0 | 13.3 | 9.3 |
| hermes-3-8b | NO_VALIDATOR | 75 | 54.7 | [43.4, 65.4] | 20.0 | 18.7 | 6.7 |
| hermes-3-8b | PROPOSED | 75 | 54.7 | [43.4, 65.4] | 18.7 | 20.0 | 6.7 |
| hermes-3-8b | RAG | 75 | 18.7 | [11.5, 28.9] | 26.7 | 28.0 | 26.7 |
| mistral-7b | DATA | 75 | 57.3 | [46.1, 67.9] | 34.7 | 2.7 | 5.3 |
| mistral-7b | LLM | 75 | 16.0 | [9.4, 25.9] | 30.7 | 1.3 | 52.0 |
| mistral-7b | NEITHER | 75 | 60.0 | [48.7, 70.3] | 33.3 | 2.7 | 4.0 |
| mistral-7b | NO_HANDBOOK | 75 | 65.3 | [54.1, 75.1] | 22.7 | 2.7 | 9.3 |
| mistral-7b | NO_VALIDATOR | 75 | 64.0 | [52.7, 73.9] | 24.0 | 4.0 | 8.0 |
| mistral-7b | PROPOSED | 75 | 64.0 | [52.7, 73.9] | 20.0 | 4.0 | 12.0 |
| mistral-7b | RAG | 75 | 18.7 | [11.5, 28.9] | 30.7 | 0.0 | 50.7 |
| qwen2.5-7b | DATA | 75 | 76.0 | [65.2, 84.2] | 16.0 | 5.3 | 2.7 |
| qwen2.5-7b | LLM | 75 | 26.7 | [18.0, 37.6] | 16.0 | 24.0 | 33.3 |
| qwen2.5-7b | NEITHER | 75 | 76.0 | [65.2, 84.2] | 8.0 | 14.7 | 1.3 |
| qwen2.5-7b | NO_HANDBOOK | 75 | 76.0 | [65.2, 84.2] | 8.0 | 14.7 | 1.3 |
| qwen2.5-7b | NO_VALIDATOR | 75 | 73.3 | [62.4, 82.0] | 9.3 | 16.0 | 1.3 |
| qwen2.5-7b | PROPOSED | 75 | 73.3 | [62.4, 82.0] | 9.3 | 17.3 | 0.0 |
| qwen2.5-7b | RAG | 75 | 34.7 | [24.9, 45.9] | 24.0 | 1.3 | 40.0 |

### Paired tests PROPOSED vs other modes, free set

| model | contrast | n_pairs | only_PROPOSED | only_DATA | p_exact_mcnemar | only_LLM | only_NEITHER | only_NO_HANDBOOK | only_NO_VALIDATOR | only_RAG | bonferroni_threshold | significant_after_bonferroni |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma-2-9b | PROPOSED vs DATA | 75 | 6 | 1.0 | 0.125 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs DATA | 75 | 10 | 14.0 | 0.541 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs DATA | 75 | 6 | 1.0 | 0.125 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs DATA | 75 | 2 | 4.0 | 0.688 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs LLM | 75 | 52 | nan | 4.44e-16 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs LLM | 75 | 31 | nan | 1.31e-07 | 2.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs LLM | 75 | 38 | nan | 1.49e-09 | 2.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs LLM | 75 | 35 | nan | 5.82e-11 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| gemma-2-9b | PROPOSED vs NEITHER | 75 | 3 | nan | 0.625 | nan | 1.0 | nan | nan | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NEITHER | 75 | 5 | nan | 0.774 | nan | 7.0 | nan | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NEITHER | 75 | 6 | nan | 0.508 | nan | 3.0 | nan | nan | nan | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs NEITHER | 75 | 1 | nan | 0.625 | nan | 3.0 | nan | nan | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs NO_HANDBOOK | 75 | 2 | nan | 1.0 | nan | nan | 1.0 | nan | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NO_HANDBOOK | 75 | 3 | nan | 1.0 | nan | nan | 2.0 | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NO_HANDBOOK | 75 | 3 | nan | 1.0 | nan | nan | 4.0 | nan | nan | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 75 | 1 | nan | 0.625 | nan | nan | 3.0 | nan | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs NO_VALIDATOR | 75 | 1 | nan | 1.0 | nan | nan | nan | 1.0 | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NO_VALIDATOR | 75 | 3 | nan | 1.0 | nan | nan | nan | 3.0 | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NO_VALIDATOR | 75 | 2 | nan | 1.0 | nan | nan | nan | 2.0 | nan | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs NO_VALIDATOR | 75 | 2 | nan | 1.0 | nan | nan | nan | 2.0 | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs RAG | 75 | 43 | nan | 2.27e-13 | nan | nan | nan | nan | 0.0 | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs RAG | 75 | 27 | nan | 1.49e-08 | nan | nan | nan | nan | 0.0 | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs RAG | 75 | 37 | nan | 1.95e-08 | nan | nan | nan | nan | 3.0 | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs RAG | 75 | 31 | nan | 1.31e-07 | nan | nan | nan | nan | 2.0 | 0.0020833333333333333 | True |

### Accuracy, manual set

| model | mode | n | correct_% | ci95 | wrong_% | abstain_% | unparsed_% |
|---|---|---|---|---|---|---|---|
| gemma-2-9b | DATA | 30 | 16.7 | [7.3, 33.6] | 0.0 | 83.3 | 0.0 |
| gemma-2-9b | LLM | 30 | 20.0 | [9.5, 37.3] | 80.0 | 0.0 | 0.0 |
| gemma-2-9b | NEITHER | 30 | 26.7 | [14.2, 44.4] | 56.7 | 16.7 | 0.0 |
| gemma-2-9b | NO_HANDBOOK | 30 | 26.7 | [14.2, 44.4] | 56.7 | 16.7 | 0.0 |
| gemma-2-9b | NO_VALIDATOR | 30 | 76.7 | [59.1, 88.2] | 20.0 | 3.3 | 0.0 |
| gemma-2-9b | PROPOSED | 30 | 76.7 | [59.1, 88.2] | 20.0 | 3.3 | 0.0 |
| gemma-2-9b | RAG | 30 | 46.7 | [30.2, 63.9] | 50.0 | 3.3 | 0.0 |
| hermes-3-8b | DATA | 30 | 16.7 | [7.3, 33.6] | 0.0 | 83.3 | 0.0 |
| hermes-3-8b | LLM | 30 | 13.3 | [5.3, 29.7] | 83.3 | 3.3 | 0.0 |
| hermes-3-8b | NEITHER | 30 | 16.7 | [7.3, 33.6] | 0.0 | 83.3 | 0.0 |
| hermes-3-8b | NO_HANDBOOK | 30 | 16.7 | [7.3, 33.6] | 0.0 | 83.3 | 0.0 |
| hermes-3-8b | NO_VALIDATOR | 30 | 43.3 | [27.4, 60.8] | 26.7 | 30.0 | 0.0 |
| hermes-3-8b | PROPOSED | 30 | 43.3 | [27.4, 60.8] | 26.7 | 30.0 | 0.0 |
| hermes-3-8b | RAG | 30 | 40.0 | [24.6, 57.7] | 60.0 | 0.0 | 0.0 |
| mistral-7b | DATA | 30 | 26.7 | [14.2, 44.4] | 23.3 | 50.0 | 0.0 |
| mistral-7b | LLM | 30 | 13.3 | [5.3, 29.7] | 83.3 | 3.3 | 0.0 |
| mistral-7b | NEITHER | 30 | 30.0 | [16.7, 47.9] | 50.0 | 20.0 | 0.0 |
| mistral-7b | NO_HANDBOOK | 30 | 30.0 | [16.7, 47.9] | 50.0 | 20.0 | 0.0 |
| mistral-7b | NO_VALIDATOR | 30 | 73.3 | [55.6, 85.8] | 20.0 | 6.7 | 0.0 |
| mistral-7b | PROPOSED | 30 | 73.3 | [55.6, 85.8] | 20.0 | 6.7 | 0.0 |
| mistral-7b | RAG | 30 | 46.7 | [30.2, 63.9] | 53.3 | 0.0 | 0.0 |
| qwen2.5-7b | DATA | 30 | 16.7 | [7.3, 33.6] | 0.0 | 83.3 | 0.0 |
| qwen2.5-7b | LLM | 30 | 23.3 | [11.8, 40.9] | 73.3 | 3.3 | 0.0 |
| qwen2.5-7b | NEITHER | 30 | 20.0 | [9.5, 37.3] | 23.3 | 56.7 | 0.0 |
| qwen2.5-7b | NO_HANDBOOK | 30 | 20.0 | [9.5, 37.3] | 23.3 | 56.7 | 0.0 |
| qwen2.5-7b | NO_VALIDATOR | 30 | 80.0 | [62.7, 90.5] | 16.7 | 3.3 | 0.0 |
| qwen2.5-7b | PROPOSED | 30 | 80.0 | [62.7, 90.5] | 16.7 | 3.3 | 0.0 |
| qwen2.5-7b | RAG | 30 | 33.3 | [19.2, 51.2] | 66.7 | 0.0 | 0.0 |

### Paired tests PROPOSED vs other modes, manual set

| model | contrast | n_pairs | only_PROPOSED | only_DATA | p_exact_mcnemar | only_LLM | only_NEITHER | only_NO_HANDBOOK | only_NO_VALIDATOR | only_RAG | bonferroni_threshold | significant_after_bonferroni |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma-2-9b | PROPOSED vs DATA | 30 | 18 | 0.0 | 7.63e-06 | nan | nan | nan | nan | nan | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs DATA | 30 | 8 | 0.0 | 0.00781 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs DATA | 30 | 14 | 0.0 | 0.000122 | nan | nan | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs DATA | 30 | 19 | 0.0 | 3.81e-06 | nan | nan | nan | nan | nan | 0.0020833333333333333 | True |
| gemma-2-9b | PROPOSED vs LLM | 30 | 18 | nan | 7.63e-05 | 1.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs LLM | 30 | 10 | nan | 0.0117 | 1.0 | nan | nan | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs LLM | 30 | 18 | nan | 7.63e-06 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs LLM | 30 | 17 | nan | 1.53e-05 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| gemma-2-9b | PROPOSED vs NEITHER | 30 | 16 | nan | 0.000275 | nan | 1.0 | nan | nan | nan | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs NEITHER | 30 | 8 | nan | 0.00781 | nan | 0.0 | nan | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NEITHER | 30 | 13 | nan | 0.000244 | nan | 0.0 | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs NEITHER | 30 | 18 | nan | 7.63e-06 | nan | 0.0 | nan | nan | nan | 0.0020833333333333333 | True |
| gemma-2-9b | PROPOSED vs NO_HANDBOOK | 30 | 16 | nan | 0.000275 | nan | nan | 1.0 | nan | nan | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs NO_HANDBOOK | 30 | 8 | nan | 0.00781 | nan | nan | 0.0 | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NO_HANDBOOK | 30 | 13 | nan | 0.000244 | nan | nan | 0.0 | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 30 | 18 | nan | 7.63e-06 | nan | nan | 0.0 | nan | nan | 0.0020833333333333333 | True |
| gemma-2-9b | PROPOSED vs NO_VALIDATOR | 30 | 0 | nan | 1.0 | nan | nan | nan | 0.0 | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NO_VALIDATOR | 30 | 0 | nan | 1.0 | nan | nan | nan | 0.0 | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NO_VALIDATOR | 30 | 0 | nan | 1.0 | nan | nan | nan | 0.0 | nan | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs NO_VALIDATOR | 30 | 0 | nan | 1.0 | nan | nan | nan | 0.0 | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs RAG | 30 | 10 | nan | 0.0117 | nan | nan | nan | nan | 1.0 | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs RAG | 30 | 5 | nan | 1.0 | nan | nan | nan | nan | 4.0 | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs RAG | 30 | 11 | nan | 0.0574 | nan | nan | nan | nan | 3.0 | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs RAG | 30 | 15 | nan | 0.000519 | nan | nan | nan | nan | 1.0 | 0.0020833333333333333 | True |

### Component contrasts (Bonferroni family of 12 = 4 models x 3 components, per row group)

| set | component | model | contrast | n_pairs | only_PROPOSED | only_other | p_exact_mcnemar | only_first | only_second | bonferroni_threshold | significant_after_bonferroni |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dev | evidence-only vs full | gemma-2-9b | PROPOSED vs DATA | 107 | 7.0 | 0.0 | 0.0156 | nan | nan | 0.004166666666666667 | False |
| dev | evidence-only vs full | hermes-3-8b | PROPOSED vs DATA | 107 | 16.0 | 4.0 | 0.0118 | nan | nan | 0.004166666666666667 | False |
| dev | evidence-only vs full | mistral-7b | PROPOSED vs DATA | 107 | 23.0 | 5.0 | 0.000912 | nan | nan | 0.004166666666666667 | True |
| dev | evidence-only vs full | qwen2.5-7b | PROPOSED vs DATA | 107 | 3.0 | 6.0 | 0.508 | nan | nan | 0.004166666666666667 | False |
| dev | validator | gemma-2-9b | PROPOSED vs NO_VALIDATOR | 107 | 6.0 | 0.0 | 0.0312 | nan | nan | 0.004166666666666667 | False |
| dev | validator | hermes-3-8b | PROPOSED vs NO_VALIDATOR | 107 | 7.0 | 1.0 | 0.0703 | nan | nan | 0.004166666666666667 | False |
| dev | validator | mistral-7b | PROPOSED vs NO_VALIDATOR | 107 | 28.0 | 1.0 | 1.12e-07 | nan | nan | 0.004166666666666667 | True |
| dev | validator | qwen2.5-7b | PROPOSED vs NO_VALIDATOR | 107 | 4.0 | 2.0 | 0.688 | nan | nan | 0.004166666666666667 | False |
| dev | handbook | gemma-2-9b | PROPOSED vs NO_HANDBOOK | 107 | 1.0 | 0.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev | handbook | hermes-3-8b | PROPOSED vs NO_HANDBOOK | 107 | 3.0 | 2.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev | handbook | mistral-7b | PROPOSED vs NO_HANDBOOK | 107 | 1.0 | 7.0 | 0.0703 | nan | nan | 0.004166666666666667 | False |
| dev | handbook | qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 107 | 0.0 | 3.0 | 0.25 | nan | nan | 0.004166666666666667 | False |
| dev | validator, same template (no handbook) | gemma-2-9b | NO_HANDBOOK vs NEITHER | 107 | 6.0 | 1.0 | 0.125 | nan | nan | 0.004166666666666667 | False |
| dev | validator, same template (no handbook) | hermes-3-8b | NO_HANDBOOK vs NEITHER | 107 | 5.0 | 0.0 | 0.0625 | nan | nan | 0.004166666666666667 | False |
| dev | validator, same template (no handbook) | mistral-7b | NO_HANDBOOK vs NEITHER | 107 | 31.0 | 1.0 | 1.54e-08 | nan | nan | 0.004166666666666667 | True |
| dev | validator, same template (no handbook) | qwen2.5-7b | NO_HANDBOOK vs NEITHER | 107 | 2.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev | handbook, same template (no validator) | gemma-2-9b | NO_VALIDATOR vs NEITHER | 107 | 2.0 | 2.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev | handbook, same template (no validator) | hermes-3-8b | NO_VALIDATOR vs NEITHER | 107 | 3.0 | 3.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev | handbook, same template (no validator) | mistral-7b | NO_VALIDATOR vs NEITHER | 107 | 1.0 | 4.0 | 0.375 | nan | nan | 0.004166666666666667 | False |
| dev | handbook, same template (no validator) | qwen2.5-7b | NO_VALIDATOR vs NEITHER | 107 | 0.0 | 4.0 | 0.125 | nan | nan | 0.004166666666666667 | False |
| free | evidence-only vs full | gemma-2-9b | PROPOSED vs DATA | 64 | 6.0 | 1.0 | 0.125 | nan | nan | 0.004166666666666667 | False |
| free | evidence-only vs full | hermes-3-8b | PROPOSED vs DATA | 64 | 10.0 | 14.0 | 0.541 | nan | nan | 0.004166666666666667 | False |
| free | evidence-only vs full | mistral-7b | PROPOSED vs DATA | 64 | 6.0 | 1.0 | 0.125 | nan | nan | 0.004166666666666667 | False |
| free | evidence-only vs full | qwen2.5-7b | PROPOSED vs DATA | 64 | 2.0 | 3.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | validator | gemma-2-9b | PROPOSED vs NO_VALIDATOR | 64 | 1.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | validator | hermes-3-8b | PROPOSED vs NO_VALIDATOR | 64 | 3.0 | 3.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | validator | mistral-7b | PROPOSED vs NO_VALIDATOR | 64 | 2.0 | 2.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | validator | qwen2.5-7b | PROPOSED vs NO_VALIDATOR | 64 | 2.0 | 2.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | handbook | gemma-2-9b | PROPOSED vs NO_HANDBOOK | 64 | 2.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | handbook | hermes-3-8b | PROPOSED vs NO_HANDBOOK | 64 | 3.0 | 2.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | handbook | mistral-7b | PROPOSED vs NO_HANDBOOK | 64 | 3.0 | 4.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | handbook | qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 64 | 1.0 | 3.0 | 0.625 | nan | nan | 0.004166666666666667 | False |
| free | validator, same template (no handbook) | gemma-2-9b | NO_HANDBOOK vs NEITHER | 64 | 2.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | validator, same template (no handbook) | hermes-3-8b | NO_HANDBOOK vs NEITHER | 64 | 2.0 | 5.0 | 0.453 | nan | nan | 0.004166666666666667 | False |
| free | validator, same template (no handbook) | mistral-7b | NO_HANDBOOK vs NEITHER | 64 | 7.0 | 2.0 | 0.18 | nan | nan | 0.004166666666666667 | False |
| free | validator, same template (no handbook) | qwen2.5-7b | NO_HANDBOOK vs NEITHER | 64 | 0.0 | 0.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | handbook, same template (no validator) | gemma-2-9b | NO_VALIDATOR vs NEITHER | 64 | 2.0 | 0.0 | 0.5 | nan | nan | 0.004166666666666667 | False |
| free | handbook, same template (no validator) | hermes-3-8b | NO_VALIDATOR vs NEITHER | 64 | 2.0 | 4.0 | 0.688 | nan | nan | 0.004166666666666667 | False |
| free | handbook, same template (no validator) | mistral-7b | NO_VALIDATOR vs NEITHER | 64 | 4.0 | 0.0 | 0.125 | nan | nan | 0.004166666666666667 | False |
| free | handbook, same template (no validator) | qwen2.5-7b | NO_VALIDATOR vs NEITHER | 64 | 0.0 | 2.0 | 0.5 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | evidence-only vs full | gemma-2-9b | PROPOSED vs DATA | 171 | 13.0 | 1.0 | 0.00183 | nan | nan | 0.004166666666666667 | True |
| dev+free (pooled, in scope) | evidence-only vs full | hermes-3-8b | PROPOSED vs DATA | 171 | 26.0 | 18.0 | 0.291 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | evidence-only vs full | mistral-7b | PROPOSED vs DATA | 171 | 29.0 | 6.0 | 0.000117 | nan | nan | 0.004166666666666667 | True |
| dev+free (pooled, in scope) | evidence-only vs full | qwen2.5-7b | PROPOSED vs DATA | 171 | 5.0 | 9.0 | 0.424 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | validator | gemma-2-9b | PROPOSED vs NO_VALIDATOR | 171 | 7.0 | 1.0 | 0.0703 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | validator | hermes-3-8b | PROPOSED vs NO_VALIDATOR | 171 | 10.0 | 4.0 | 0.18 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | validator | mistral-7b | PROPOSED vs NO_VALIDATOR | 171 | 30.0 | 3.0 | 1.4e-06 | nan | nan | 0.004166666666666667 | True |
| dev+free (pooled, in scope) | validator | qwen2.5-7b | PROPOSED vs NO_VALIDATOR | 171 | 6.0 | 4.0 | 0.754 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook | gemma-2-9b | PROPOSED vs NO_HANDBOOK | 171 | 3.0 | 1.0 | 0.625 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook | hermes-3-8b | PROPOSED vs NO_HANDBOOK | 171 | 6.0 | 4.0 | 0.754 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook | mistral-7b | PROPOSED vs NO_HANDBOOK | 171 | 4.0 | 11.0 | 0.118 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook | qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 171 | 1.0 | 6.0 | 0.125 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | validator, same template (no handbook) | gemma-2-9b | NO_HANDBOOK vs NEITHER | 171 | 8.0 | 2.0 | 0.109 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | validator, same template (no handbook) | hermes-3-8b | NO_HANDBOOK vs NEITHER | 171 | 7.0 | 5.0 | 0.774 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | validator, same template (no handbook) | mistral-7b | NO_HANDBOOK vs NEITHER | 171 | 38.0 | 3.0 | 1.05e-08 | nan | nan | 0.004166666666666667 | True |
| dev+free (pooled, in scope) | validator, same template (no handbook) | qwen2.5-7b | NO_HANDBOOK vs NEITHER | 171 | 2.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook, same template (no validator) | gemma-2-9b | NO_VALIDATOR vs NEITHER | 171 | 4.0 | 2.0 | 0.688 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook, same template (no validator) | hermes-3-8b | NO_VALIDATOR vs NEITHER | 171 | 5.0 | 7.0 | 0.774 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook, same template (no validator) | mistral-7b | NO_VALIDATOR vs NEITHER | 171 | 5.0 | 4.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook, same template (no validator) | qwen2.5-7b | NO_VALIDATOR vs NEITHER | 171 | 0.0 | 6.0 | 0.0312 | nan | nan | 0.004166666666666667 | False |
| manual | handbook | gemma-2-9b | PROPOSED vs NO_HANDBOOK | 30 | nan | nan | 0.000275 | 16.0 | 1.0 | 0.004166666666666667 | True |
| manual | handbook | hermes-3-8b | PROPOSED vs NO_HANDBOOK | 30 | nan | nan | 0.00781 | 8.0 | 0.0 | 0.004166666666666667 | False |
| manual | handbook | mistral-7b | PROPOSED vs NO_HANDBOOK | 30 | nan | nan | 0.000244 | 13.0 | 0.0 | 0.004166666666666667 | True |
| manual | handbook | qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 30 | nan | nan | 7.63e-06 | 18.0 | 0.0 | 0.004166666666666667 | True |
| manual | RAG vs LLM-only | gemma-2-9b | RAG vs LLM | 30 | nan | nan | 0.0386 | 10.0 | 2.0 | 0.004166666666666667 | False |
| manual | RAG vs LLM-only | hermes-3-8b | RAG vs LLM | 30 | nan | nan | 0.0386 | 10.0 | 2.0 | 0.004166666666666667 | False |
| manual | RAG vs LLM-only | mistral-7b | RAG vs LLM | 30 | nan | nan | 0.00635 | 11.0 | 1.0 | 0.004166666666666667 | False |
| manual | RAG vs LLM-only | qwen2.5-7b | RAG vs LLM | 30 | nan | nan | 0.581 | 8.0 | 5.0 | 0.004166666666666667 | False |
| manual | PROPOSED vs RAG | gemma-2-9b | PROPOSED vs RAG | 30 | nan | nan | 0.0117 | 10.0 | 1.0 | 0.004166666666666667 | False |
| manual | PROPOSED vs RAG | hermes-3-8b | PROPOSED vs RAG | 30 | nan | nan | 1.0 | 5.0 | 4.0 | 0.004166666666666667 | False |
| manual | PROPOSED vs RAG | mistral-7b | PROPOSED vs RAG | 30 | nan | nan | 0.0574 | 11.0 | 3.0 | 0.004166666666666667 | False |
| manual | PROPOSED vs RAG | qwen2.5-7b | PROPOSED vs RAG | 30 | nan | nan | 0.000519 | 15.0 | 1.0 | 0.004166666666666667 | True |

### Majority-class baselines on Yes/No questions

| set | category | n_yes_no | expected_yes | always_No_% | always_Yes_% |
|---|---|---|---|---|---|
| dev | false_premise | 7 | 0 | 100.0 | 0.0 |
| dev | hypothesis | 48 | 11 | 77.1 | 22.9 |
| dev | ALL | 55 | 11 | 80.0 | 20.0 |
| free | hypothesis | 25 | 10 | 60.0 | 40.0 |
| free | premise | 5 | 1 | 80.0 | 20.0 |
| free | ALL | 30 | 11 | 63.3 | 36.7 |

### Free set split by scope

| model | mode | scope | n | correct_% | wrong_% | abstain_% |
|---|---|---|---|---|---|---|
| gemma-2-9b | DATA | in scope | 64 | 85.9 | 12.5 | 0.0 |
| gemma-2-9b | DATA | out of evidence | 11 | 0.0 | 9.1 | 90.9 |
| gemma-2-9b | LLM | in scope | 64 | 12.5 | 15.6 | 57.8 |
| gemma-2-9b | LLM | out of evidence | 11 | 0.0 | 0.0 | 90.9 |
| gemma-2-9b | NEITHER | in scope | 64 | 90.6 | 9.4 | 0.0 |
| gemma-2-9b | NEITHER | out of evidence | 11 | 0.0 | 36.4 | 54.5 |
| gemma-2-9b | NO_HANDBOOK | in scope | 64 | 92.2 | 7.8 | 0.0 |
| gemma-2-9b | NO_HANDBOOK | out of evidence | 11 | 0.0 | 63.6 | 36.4 |
| gemma-2-9b | NO_VALIDATOR | in scope | 64 | 93.8 | 6.2 | 0.0 |
| gemma-2-9b | NO_VALIDATOR | out of evidence | 11 | 0.0 | 27.3 | 63.6 |
| gemma-2-9b | PROPOSED | in scope | 64 | 93.8 | 6.2 | 0.0 |
| gemma-2-9b | PROPOSED | out of evidence | 11 | 0.0 | 36.4 | 54.5 |
| gemma-2-9b | RAG | in scope | 64 | 26.6 | 23.4 | 3.1 |
| gemma-2-9b | RAG | out of evidence | 11 | 0.0 | 0.0 | 9.1 |
| hermes-3-8b | DATA | in scope | 64 | 70.3 | 25.0 | 0.0 |
| hermes-3-8b | DATA | out of evidence | 11 | 0.0 | 9.1 | 81.8 |
| hermes-3-8b | LLM | in scope | 64 | 18.8 | 50.0 | 9.4 |
| hermes-3-8b | LLM | out of evidence | 11 | 0.0 | 54.5 | 18.2 |
| hermes-3-8b | NEITHER | in scope | 64 | 67.2 | 23.4 | 1.6 |
| hermes-3-8b | NEITHER | out of evidence | 11 | 0.0 | 27.3 | 54.5 |
| hermes-3-8b | NO_HANDBOOK | in scope | 64 | 62.5 | 25.0 | 4.7 |
| hermes-3-8b | NO_HANDBOOK | out of evidence | 11 | 0.0 | 18.2 | 63.6 |
| hermes-3-8b | NO_VALIDATOR | in scope | 64 | 64.1 | 23.4 | 4.7 |
| hermes-3-8b | NO_VALIDATOR | out of evidence | 11 | 0.0 | 0.0 | 100.0 |
| hermes-3-8b | PROPOSED | in scope | 64 | 64.1 | 21.9 | 6.2 |
| hermes-3-8b | PROPOSED | out of evidence | 11 | 0.0 | 0.0 | 100.0 |
| hermes-3-8b | RAG | in scope | 64 | 21.9 | 31.2 | 18.8 |
| hermes-3-8b | RAG | out of evidence | 11 | 0.0 | 0.0 | 81.8 |
| mistral-7b | DATA | in scope | 64 | 67.2 | 31.2 | 0.0 |
| mistral-7b | DATA | out of evidence | 11 | 0.0 | 54.5 | 18.2 |
| mistral-7b | LLM | in scope | 64 | 18.8 | 34.4 | 1.6 |
| mistral-7b | LLM | out of evidence | 11 | 0.0 | 9.1 | 0.0 |
| mistral-7b | NEITHER | in scope | 64 | 68.8 | 31.2 | 0.0 |
| mistral-7b | NEITHER | out of evidence | 11 | 9.1 | 45.5 | 18.2 |
| mistral-7b | NO_HANDBOOK | in scope | 64 | 76.6 | 18.8 | 0.0 |
| mistral-7b | NO_HANDBOOK | out of evidence | 11 | 0.0 | 45.5 | 18.2 |
| mistral-7b | NO_VALIDATOR | in scope | 64 | 75.0 | 25.0 | 0.0 |
| mistral-7b | NO_VALIDATOR | out of evidence | 11 | 0.0 | 18.2 | 27.3 |
| mistral-7b | PROPOSED | in scope | 64 | 75.0 | 20.3 | 0.0 |
| mistral-7b | PROPOSED | out of evidence | 11 | 0.0 | 18.2 | 27.3 |
| mistral-7b | RAG | in scope | 64 | 21.9 | 35.9 | 0.0 |
| mistral-7b | RAG | out of evidence | 11 | 0.0 | 0.0 | 0.0 |
| qwen2.5-7b | DATA | in scope | 64 | 87.5 | 12.5 | 0.0 |
| qwen2.5-7b | DATA | out of evidence | 11 | 9.1 | 36.4 | 36.4 |
| qwen2.5-7b | LLM | in scope | 64 | 31.2 | 18.8 | 17.2 |
| qwen2.5-7b | LLM | out of evidence | 11 | 0.0 | 0.0 | 63.6 |
| qwen2.5-7b | NEITHER | in scope | 64 | 89.1 | 9.4 | 0.0 |
| qwen2.5-7b | NEITHER | out of evidence | 11 | 0.0 | 0.0 | 100.0 |
| qwen2.5-7b | NO_HANDBOOK | in scope | 64 | 89.1 | 9.4 | 0.0 |
| qwen2.5-7b | NO_HANDBOOK | out of evidence | 11 | 0.0 | 0.0 | 100.0 |
| qwen2.5-7b | NO_VALIDATOR | in scope | 64 | 85.9 | 10.9 | 1.6 |
| qwen2.5-7b | NO_VALIDATOR | out of evidence | 11 | 0.0 | 0.0 | 100.0 |
| qwen2.5-7b | PROPOSED | in scope | 64 | 85.9 | 10.9 | 3.1 |
| qwen2.5-7b | PROPOSED | out of evidence | 11 | 0.0 | 0.0 | 100.0 |
| qwen2.5-7b | RAG | in scope | 64 | 40.6 | 28.1 | 0.0 |
| qwen2.5-7b | RAG | out of evidence | 11 | 0.0 | 0.0 | 9.1 |
