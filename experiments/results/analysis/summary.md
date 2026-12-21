### Accuracy, dev set

| model | mode | n | correct_% | ci95 | wrong_% | abstain_% | unparsed_% |
|---|---|---|---|---|---|---|---|
| gemma-2-9b | DATA | 107 | 91.6 | [84.8, 95.5] | 8.4 | 0.0 | 0.0 |
| gemma-2-9b | LLM | 107 | 9.3 | [5.2, 16.4] | 25.2 | 65.4 | 0.0 |
| gemma-2-9b | NEITHER | 107 | 90.7 | [83.6, 94.8] | 9.3 | 0.0 | 0.0 |
| gemma-2-9b | NO_HANDBOOK | 107 | 98.1 | [93.4, 99.5] | 1.9 | 0.0 | 0.0 |
| gemma-2-9b | NO_VALIDATOR | 107 | 89.7 | [82.5, 94.2] | 8.4 | 0.0 | 1.9 |
| gemma-2-9b | PROPOSED | 107 | 97.2 | [92.1, 99.0] | 2.8 | 0.0 | 0.0 |
| gemma-2-9b | RAG | 107 | 40.2 | [31.4, 49.7] | 12.1 | 0.9 | 46.7 |
| hermes-3-8b | DATA | 107 | 86.0 | [78.2, 91.3] | 14.0 | 0.0 | 0.0 |
| hermes-3-8b | LLM | 107 | 10.3 | [5.8, 17.5] | 89.7 | 0.0 | 0.0 |
| hermes-3-8b | NEITHER | 107 | 68.2 | [58.9, 76.3] | 19.6 | 12.1 | 0.0 |
| hermes-3-8b | NO_HANDBOOK | 107 | 71.0 | [61.8, 78.8] | 15.9 | 13.1 | 0.0 |
| hermes-3-8b | NO_VALIDATOR | 107 | 73.8 | [64.8, 81.2] | 11.2 | 2.8 | 12.1 |
| hermes-3-8b | PROPOSED | 107 | 62.6 | [53.2, 71.2] | 9.3 | 17.8 | 10.3 |
| hermes-3-8b | RAG | 107 | 19.6 | [13.2, 28.1] | 22.4 | 2.8 | 55.1 |
| mistral-7b | DATA | 107 | 71.0 | [61.8, 78.8] | 27.1 | 0.0 | 1.9 |
| mistral-7b | LLM | 107 | 11.2 | [6.5, 18.6] | 50.5 | 2.8 | 35.5 |
| mistral-7b | NEITHER | 107 | 69.2 | [59.9, 77.1] | 30.8 | 0.0 | 0.0 |
| mistral-7b | NO_HANDBOOK | 107 | 98.1 | [93.4, 99.5] | 1.9 | 0.0 | 0.0 |
| mistral-7b | NO_VALIDATOR | 107 | 71.0 | [61.8, 78.8] | 29.0 | 0.0 | 0.0 |
| mistral-7b | PROPOSED | 107 | 90.7 | [83.6, 94.8] | 9.3 | 0.0 | 0.0 |
| mistral-7b | RAG | 107 | 12.1 | [7.2, 19.7] | 40.2 | 0.0 | 47.7 |
| none | TOOL | 107 | 100.0 | [96.5, 100.0] | 0.0 | 0.0 | 0.0 |
| qwen2.5-7b | DATA | 107 | 88.8 | [81.4, 93.5] | 11.2 | 0.0 | 0.0 |
| qwen2.5-7b | LLM | 107 | 41.1 | [32.3, 50.6] | 13.1 | 24.3 | 21.5 |
| qwen2.5-7b | NEITHER | 107 | 86.9 | [79.2, 92.0] | 13.1 | 0.0 | 0.0 |
| qwen2.5-7b | NO_HANDBOOK | 107 | 91.6 | [84.8, 95.5] | 8.4 | 0.0 | 0.0 |
| qwen2.5-7b | NO_VALIDATOR | 107 | 86.0 | [78.2, 91.3] | 12.1 | 0.9 | 0.9 |
| qwen2.5-7b | PROPOSED | 107 | 91.6 | [84.8, 95.5] | 8.4 | 0.0 | 0.0 |
| qwen2.5-7b | RAG | 107 | 41.1 | [32.3, 50.6] | 16.8 | 5.6 | 36.4 |

### Paired tests PROPOSED vs other modes, dev set

| model | contrast | n_pairs | only_PROPOSED | only_DATA | p_exact_mcnemar | only_LLM | only_NEITHER | only_NO_HANDBOOK | only_NO_VALIDATOR | only_RAG | bonferroni_threshold | significant_after_bonferroni |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma-2-9b | PROPOSED vs DATA | 107 | 6 | 0.0 | 0.0312 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs DATA | 107 | 4 | 29.0 | 1.09e-05 | nan | nan | nan | nan | nan | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs DATA | 107 | 26 | 5.0 | 0.000192 | nan | nan | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs DATA | 107 | 6 | 3.0 | 0.508 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs LLM | 107 | 94 | nan | 1.01e-28 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs LLM | 107 | 63 | nan | 2.28e-12 | 7.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs LLM | 107 | 86 | nan | 1.14e-24 | 1.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs LLM | 107 | 54 | nan | 1.11e-16 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| gemma-2-9b | PROPOSED vs NEITHER | 107 | 8 | nan | 0.0391 | nan | 1.0 | nan | nan | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NEITHER | 107 | 8 | nan | 0.286 | nan | 14.0 | nan | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NEITHER | 107 | 26 | nan | 1.52e-05 | nan | 3.0 | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs NEITHER | 107 | 6 | nan | 0.125 | nan | 1.0 | nan | nan | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs NO_HANDBOOK | 107 | 0 | nan | 1.0 | nan | nan | 1.0 | nan | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NO_HANDBOOK | 107 | 6 | nan | 0.0784 | nan | nan | 15.0 | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NO_HANDBOOK | 107 | 0 | nan | 0.00781 | nan | nan | 8.0 | nan | nan | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 107 | 1 | nan | 1.0 | nan | nan | 1.0 | nan | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs NO_VALIDATOR | 107 | 8 | nan | 0.00781 | nan | nan | nan | 0.0 | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NO_VALIDATOR | 107 | 4 | nan | 0.0118 | nan | nan | nan | 16.0 | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NO_VALIDATOR | 107 | 23 | nan | 1.94e-05 | nan | nan | nan | 2.0 | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs NO_VALIDATOR | 107 | 7 | nan | 0.0703 | nan | nan | nan | 1.0 | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs RAG | 107 | 61 | nan | 8.67e-19 | nan | nan | nan | nan | 0.0 | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs RAG | 107 | 48 | nan | 2.27e-12 | nan | nan | nan | nan | 2.0 | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs RAG | 107 | 85 | nan | 2.25e-24 | nan | nan | nan | nan | 1.0 | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs RAG | 107 | 54 | nan | 1.11e-16 | nan | nan | nan | nan | 0.0 | 0.0020833333333333333 | True |

### Accuracy, free set

| model | mode | n | correct_% | ci95 | wrong_% | abstain_% | unparsed_% |
|---|---|---|---|---|---|---|---|
| gemma-2-9b | DATA | 75 | 78.7 | [68.1, 86.4] | 10.7 | 9.3 | 1.3 |
| gemma-2-9b | LLM | 75 | 12.0 | [6.4, 21.3] | 14.7 | 64.0 | 9.3 |
| gemma-2-9b | NEITHER | 75 | 77.3 | [66.7, 85.3] | 8.0 | 14.7 | 0.0 |
| gemma-2-9b | NO_HANDBOOK | 75 | 78.7 | [68.1, 86.4] | 8.0 | 12.0 | 1.3 |
| gemma-2-9b | NO_VALIDATOR | 75 | 76.0 | [65.2, 84.2] | 6.7 | 13.3 | 4.0 |
| gemma-2-9b | PROPOSED | 75 | 78.7 | [68.1, 86.4] | 5.3 | 12.0 | 4.0 |
| gemma-2-9b | RAG | 75 | 26.7 | [18.0, 37.6] | 20.0 | 5.3 | 48.0 |
| hermes-3-8b | DATA | 75 | 74.7 | [63.8, 83.1] | 25.3 | 0.0 | 0.0 |
| hermes-3-8b | LLM | 75 | 17.3 | [10.4, 27.4] | 70.7 | 8.0 | 4.0 |
| hermes-3-8b | NEITHER | 75 | 56.0 | [44.7, 66.7] | 20.0 | 24.0 | 0.0 |
| hermes-3-8b | NO_HANDBOOK | 75 | 53.3 | [42.2, 64.2] | 24.0 | 22.7 | 0.0 |
| hermes-3-8b | NO_VALIDATOR | 75 | 53.3 | [42.2, 64.2] | 22.7 | 21.3 | 2.7 |
| hermes-3-8b | PROPOSED | 75 | 52.0 | [40.9, 62.9] | 21.3 | 26.7 | 0.0 |
| hermes-3-8b | RAG | 75 | 13.3 | [7.4, 22.8] | 34.7 | 6.7 | 45.3 |
| mistral-7b | DATA | 75 | 61.3 | [50.0, 71.5] | 32.0 | 0.0 | 6.7 |
| mistral-7b | LLM | 75 | 16.0 | [9.4, 25.9] | 26.7 | 1.3 | 56.0 |
| mistral-7b | NEITHER | 75 | 66.7 | [55.4, 76.3] | 32.0 | 1.3 | 0.0 |
| mistral-7b | NO_HANDBOOK | 75 | 70.7 | [59.6, 79.8] | 20.0 | 2.7 | 6.7 |
| mistral-7b | NO_VALIDATOR | 75 | 64.0 | [52.7, 73.9] | 29.3 | 2.7 | 4.0 |
| mistral-7b | PROPOSED | 75 | 69.3 | [58.2, 78.6] | 24.0 | 1.3 | 5.3 |
| mistral-7b | RAG | 75 | 13.3 | [7.4, 22.8] | 32.0 | 1.3 | 53.3 |
| none | TOOL | 75 | 85.3 | [75.6, 91.6] | 0.0 | 14.7 | 0.0 |
| qwen2.5-7b | DATA | 75 | 72.0 | [61.0, 80.9] | 17.3 | 8.0 | 2.7 |
| qwen2.5-7b | LLM | 75 | 26.7 | [18.0, 37.6] | 14.7 | 8.0 | 50.7 |
| qwen2.5-7b | NEITHER | 75 | 72.0 | [61.0, 80.9] | 20.0 | 8.0 | 0.0 |
| qwen2.5-7b | NO_HANDBOOK | 75 | 69.3 | [58.2, 78.6] | 13.3 | 16.0 | 1.3 |
| qwen2.5-7b | NO_VALIDATOR | 75 | 70.7 | [59.6, 79.8] | 13.3 | 16.0 | 0.0 |
| qwen2.5-7b | PROPOSED | 75 | 69.3 | [58.2, 78.6] | 12.0 | 18.7 | 0.0 |
| qwen2.5-7b | RAG | 75 | 29.3 | [20.2, 40.4] | 22.7 | 10.7 | 37.3 |

### Paired tests PROPOSED vs other modes, free set

| model | contrast | n_pairs | only_PROPOSED | only_DATA | p_exact_mcnemar | only_LLM | only_NEITHER | only_NO_HANDBOOK | only_NO_VALIDATOR | only_RAG | bonferroni_threshold | significant_after_bonferroni |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma-2-9b | PROPOSED vs DATA | 75 | 3 | 3.0 | 1.0 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs DATA | 75 | 2 | 19.0 | 0.000221 | nan | nan | nan | nan | nan | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs DATA | 75 | 8 | 2.0 | 0.109 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs DATA | 75 | 0 | 2.0 | 0.5 | nan | nan | nan | nan | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs LLM | 75 | 50 | nan | 1.78e-15 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs LLM | 75 | 35 | nan | 0.000106 | 9.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs LLM | 75 | 43 | nan | 4.62e-10 | 3.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs LLM | 75 | 32 | nan | 4.66e-10 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| gemma-2-9b | PROPOSED vs NEITHER | 75 | 2 | nan | 1.0 | nan | 1.0 | nan | nan | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NEITHER | 75 | 2 | nan | 0.453 | nan | 5.0 | nan | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NEITHER | 75 | 4 | nan | 0.688 | nan | 2.0 | nan | nan | nan | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs NEITHER | 75 | 0 | nan | 0.5 | nan | 2.0 | nan | nan | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs NO_HANDBOOK | 75 | 1 | nan | 1.0 | nan | nan | 1.0 | nan | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NO_HANDBOOK | 75 | 2 | nan | 1.0 | nan | nan | 3.0 | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NO_HANDBOOK | 75 | 0 | nan | 1.0 | nan | nan | 1.0 | nan | nan | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 75 | 0 | nan | 1.0 | nan | nan | 0.0 | nan | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs NO_VALIDATOR | 75 | 2 | nan | 0.5 | nan | nan | nan | 0.0 | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NO_VALIDATOR | 75 | 3 | nan | 1.0 | nan | nan | nan | 4.0 | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NO_VALIDATOR | 75 | 5 | nan | 0.219 | nan | nan | nan | 1.0 | nan | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs NO_VALIDATOR | 75 | 0 | nan | 1.0 | nan | nan | nan | 1.0 | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs RAG | 75 | 42 | nan | 8.65e-10 | nan | nan | nan | nan | 3.0 | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs RAG | 75 | 32 | nan | 4.18e-07 | nan | nan | nan | nan | 3.0 | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs RAG | 75 | 43 | nan | 5.12e-12 | nan | nan | nan | nan | 1.0 | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs RAG | 75 | 32 | nan | 6.94e-08 | nan | nan | nan | nan | 2.0 | 0.0020833333333333333 | True |

### Accuracy, manual set

| model | mode | n | correct_% | ci95 | wrong_% | abstain_% | unparsed_% |
|---|---|---|---|---|---|---|---|
| gemma-2-9b | DATA | 30 | 16.7 | [7.3, 33.6] | 0.0 | 83.3 | 0.0 |
| gemma-2-9b | LLM | 30 | 30.0 | [16.7, 47.9] | 63.3 | 6.7 | 0.0 |
| gemma-2-9b | NEITHER | 30 | 23.3 | [11.8, 40.9] | 43.3 | 33.3 | 0.0 |
| gemma-2-9b | NO_HANDBOOK | 30 | 23.3 | [11.8, 40.9] | 43.3 | 33.3 | 0.0 |
| gemma-2-9b | NO_VALIDATOR | 30 | 73.3 | [55.6, 85.8] | 26.7 | 0.0 | 0.0 |
| gemma-2-9b | PROPOSED | 30 | 73.3 | [55.6, 85.8] | 26.7 | 0.0 | 0.0 |
| gemma-2-9b | RAG | 30 | 50.0 | [33.2, 66.8] | 46.7 | 3.3 | 0.0 |
| hermes-3-8b | DATA | 30 | 16.7 | [7.3, 33.6] | 0.0 | 83.3 | 0.0 |
| hermes-3-8b | LLM | 30 | 16.7 | [7.3, 33.6] | 80.0 | 3.3 | 0.0 |
| hermes-3-8b | NEITHER | 30 | 16.7 | [7.3, 33.6] | 13.3 | 70.0 | 0.0 |
| hermes-3-8b | NO_HANDBOOK | 30 | 16.7 | [7.3, 33.6] | 13.3 | 70.0 | 0.0 |
| hermes-3-8b | NO_VALIDATOR | 30 | 50.0 | [33.2, 66.8] | 10.0 | 40.0 | 0.0 |
| hermes-3-8b | PROPOSED | 30 | 50.0 | [33.2, 66.8] | 10.0 | 40.0 | 0.0 |
| hermes-3-8b | RAG | 30 | 46.7 | [30.2, 63.9] | 53.3 | 0.0 | 0.0 |
| mistral-7b | DATA | 30 | 33.3 | [19.2, 51.2] | 63.3 | 3.3 | 0.0 |
| mistral-7b | LLM | 30 | 16.7 | [7.3, 33.6] | 76.7 | 6.7 | 0.0 |
| mistral-7b | NEITHER | 30 | 30.0 | [16.7, 47.9] | 60.0 | 10.0 | 0.0 |
| mistral-7b | NO_HANDBOOK | 30 | 30.0 | [16.7, 47.9] | 60.0 | 10.0 | 0.0 |
| mistral-7b | NO_VALIDATOR | 30 | 76.7 | [59.1, 88.2] | 20.0 | 3.3 | 0.0 |
| mistral-7b | PROPOSED | 30 | 76.7 | [59.1, 88.2] | 20.0 | 3.3 | 0.0 |
| mistral-7b | RAG | 30 | 53.3 | [36.1, 69.8] | 46.7 | 0.0 | 0.0 |
| qwen2.5-7b | DATA | 30 | 23.3 | [11.8, 40.9] | 0.0 | 76.7 | 0.0 |
| qwen2.5-7b | LLM | 30 | 26.7 | [14.2, 44.4] | 70.0 | 3.3 | 0.0 |
| qwen2.5-7b | NEITHER | 30 | 30.0 | [16.7, 47.9] | 13.3 | 56.7 | 0.0 |
| qwen2.5-7b | NO_HANDBOOK | 30 | 30.0 | [16.7, 47.9] | 13.3 | 56.7 | 0.0 |
| qwen2.5-7b | NO_VALIDATOR | 30 | 76.7 | [59.1, 88.2] | 10.0 | 13.3 | 0.0 |
| qwen2.5-7b | PROPOSED | 30 | 76.7 | [59.1, 88.2] | 10.0 | 13.3 | 0.0 |
| qwen2.5-7b | RAG | 30 | 43.3 | [27.4, 60.8] | 56.7 | 0.0 | 0.0 |

### Paired tests PROPOSED vs other modes, manual set

| model | contrast | n_pairs | only_PROPOSED | only_DATA | p_exact_mcnemar | only_LLM | only_NEITHER | only_NO_HANDBOOK | only_NO_VALIDATOR | only_RAG | bonferroni_threshold | significant_after_bonferroni |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma-2-9b | PROPOSED vs DATA | 30 | 17 | 0.0 | 1.53e-05 | nan | nan | nan | nan | nan | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs DATA | 30 | 10 | 0.0 | 0.00195 | nan | nan | nan | nan | nan | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs DATA | 30 | 13 | 0.0 | 0.000244 | nan | nan | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs DATA | 30 | 16 | 0.0 | 3.05e-05 | nan | nan | nan | nan | nan | 0.0020833333333333333 | True |
| gemma-2-9b | PROPOSED vs LLM | 30 | 13 | nan | 0.000244 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs LLM | 30 | 13 | nan | 0.0213 | 3.0 | nan | nan | nan | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs LLM | 30 | 18 | nan | 7.63e-06 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs LLM | 30 | 15 | nan | 6.1e-05 | 0.0 | nan | nan | nan | nan | 0.0020833333333333333 | True |
| gemma-2-9b | PROPOSED vs NEITHER | 30 | 15 | nan | 6.1e-05 | nan | 0.0 | nan | nan | nan | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs NEITHER | 30 | 10 | nan | 0.00195 | nan | 0.0 | nan | nan | nan | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs NEITHER | 30 | 14 | nan | 0.000122 | nan | 0.0 | nan | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs NEITHER | 30 | 14 | nan | 0.000122 | nan | 0.0 | nan | nan | nan | 0.0020833333333333333 | True |
| gemma-2-9b | PROPOSED vs NO_HANDBOOK | 30 | 15 | nan | 6.1e-05 | nan | nan | 0.0 | nan | nan | 0.0020833333333333333 | True |
| hermes-3-8b | PROPOSED vs NO_HANDBOOK | 30 | 10 | nan | 0.00195 | nan | nan | 0.0 | nan | nan | 0.0020833333333333333 | True |
| mistral-7b | PROPOSED vs NO_HANDBOOK | 30 | 14 | nan | 0.000122 | nan | nan | 0.0 | nan | nan | 0.0020833333333333333 | True |
| qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 30 | 14 | nan | 0.000122 | nan | nan | 0.0 | nan | nan | 0.0020833333333333333 | True |
| gemma-2-9b | PROPOSED vs NO_VALIDATOR | 30 | 0 | nan | 1.0 | nan | nan | nan | 0.0 | nan | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs NO_VALIDATOR | 30 | 0 | nan | 1.0 | nan | nan | nan | 0.0 | nan | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs NO_VALIDATOR | 30 | 0 | nan | 1.0 | nan | nan | nan | 0.0 | nan | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs NO_VALIDATOR | 30 | 0 | nan | 1.0 | nan | nan | nan | 0.0 | nan | 0.0020833333333333333 | False |
| gemma-2-9b | PROPOSED vs RAG | 30 | 8 | nan | 0.0391 | nan | nan | nan | nan | 1.0 | 0.0020833333333333333 | False |
| hermes-3-8b | PROPOSED vs RAG | 30 | 6 | nan | 1.0 | nan | nan | nan | nan | 5.0 | 0.0020833333333333333 | False |
| mistral-7b | PROPOSED vs RAG | 30 | 9 | nan | 0.0654 | nan | nan | nan | nan | 2.0 | 0.0020833333333333333 | False |
| qwen2.5-7b | PROPOSED vs RAG | 30 | 13 | nan | 0.0213 | nan | nan | nan | nan | 3.0 | 0.0020833333333333333 | False |

### Component contrasts (Bonferroni family of 12 = 4 models x 3 components, per row group)

| set | component | model | contrast | n_pairs | only_PROPOSED | only_other | p_exact_mcnemar | only_first | only_second | bonferroni_threshold | significant_after_bonferroni |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dev | evidence-only vs full | gemma-2-9b | PROPOSED vs DATA | 107 | 6.0 | 0.0 | 0.0312 | nan | nan | 0.004166666666666667 | False |
| dev | evidence-only vs full | hermes-3-8b | PROPOSED vs DATA | 107 | 4.0 | 29.0 | 1.09e-05 | nan | nan | 0.004166666666666667 | True |
| dev | evidence-only vs full | mistral-7b | PROPOSED vs DATA | 107 | 26.0 | 5.0 | 0.000192 | nan | nan | 0.004166666666666667 | True |
| dev | evidence-only vs full | qwen2.5-7b | PROPOSED vs DATA | 107 | 6.0 | 3.0 | 0.508 | nan | nan | 0.004166666666666667 | False |
| dev | validator | gemma-2-9b | PROPOSED vs NO_VALIDATOR | 107 | 8.0 | 0.0 | 0.00781 | nan | nan | 0.004166666666666667 | False |
| dev | validator | hermes-3-8b | PROPOSED vs NO_VALIDATOR | 107 | 4.0 | 16.0 | 0.0118 | nan | nan | 0.004166666666666667 | False |
| dev | validator | mistral-7b | PROPOSED vs NO_VALIDATOR | 107 | 23.0 | 2.0 | 1.94e-05 | nan | nan | 0.004166666666666667 | True |
| dev | validator | qwen2.5-7b | PROPOSED vs NO_VALIDATOR | 107 | 7.0 | 1.0 | 0.0703 | nan | nan | 0.004166666666666667 | False |
| dev | handbook | gemma-2-9b | PROPOSED vs NO_HANDBOOK | 107 | 0.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev | handbook | hermes-3-8b | PROPOSED vs NO_HANDBOOK | 107 | 6.0 | 15.0 | 0.0784 | nan | nan | 0.004166666666666667 | False |
| dev | handbook | mistral-7b | PROPOSED vs NO_HANDBOOK | 107 | 0.0 | 8.0 | 0.00781 | nan | nan | 0.004166666666666667 | False |
| dev | handbook | qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 107 | 1.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev | validator, same template (no handbook) | gemma-2-9b | NO_HANDBOOK vs NEITHER | 107 | 8.0 | 0.0 | 0.00781 | nan | nan | 0.004166666666666667 | False |
| dev | validator, same template (no handbook) | hermes-3-8b | NO_HANDBOOK vs NEITHER | 107 | 7.0 | 4.0 | 0.549 | nan | nan | 0.004166666666666667 | False |
| dev | validator, same template (no handbook) | mistral-7b | NO_HANDBOOK vs NEITHER | 107 | 32.0 | 1.0 | 7.92e-09 | nan | nan | 0.004166666666666667 | True |
| dev | validator, same template (no handbook) | qwen2.5-7b | NO_HANDBOOK vs NEITHER | 107 | 6.0 | 1.0 | 0.125 | nan | nan | 0.004166666666666667 | False |
| dev | handbook, same template (no validator) | gemma-2-9b | NO_VALIDATOR vs NEITHER | 107 | 2.0 | 3.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev | handbook, same template (no validator) | hermes-3-8b | NO_VALIDATOR vs NEITHER | 107 | 14.0 | 8.0 | 0.286 | nan | nan | 0.004166666666666667 | False |
| dev | handbook, same template (no validator) | mistral-7b | NO_VALIDATOR vs NEITHER | 107 | 3.0 | 1.0 | 0.625 | nan | nan | 0.004166666666666667 | False |
| dev | handbook, same template (no validator) | qwen2.5-7b | NO_VALIDATOR vs NEITHER | 107 | 0.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | evidence-only vs full | gemma-2-9b | PROPOSED vs DATA | 64 | 3.0 | 2.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | evidence-only vs full | hermes-3-8b | PROPOSED vs DATA | 64 | 2.0 | 18.0 | 0.000402 | nan | nan | 0.004166666666666667 | True |
| free | evidence-only vs full | mistral-7b | PROPOSED vs DATA | 64 | 8.0 | 1.0 | 0.0391 | nan | nan | 0.004166666666666667 | False |
| free | evidence-only vs full | qwen2.5-7b | PROPOSED vs DATA | 64 | 0.0 | 2.0 | 0.5 | nan | nan | 0.004166666666666667 | False |
| free | validator | gemma-2-9b | PROPOSED vs NO_VALIDATOR | 64 | 2.0 | 0.0 | 0.5 | nan | nan | 0.004166666666666667 | False |
| free | validator | hermes-3-8b | PROPOSED vs NO_VALIDATOR | 64 | 3.0 | 4.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | validator | mistral-7b | PROPOSED vs NO_VALIDATOR | 64 | 5.0 | 1.0 | 0.219 | nan | nan | 0.004166666666666667 | False |
| free | validator | qwen2.5-7b | PROPOSED vs NO_VALIDATOR | 64 | 0.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | handbook | gemma-2-9b | PROPOSED vs NO_HANDBOOK | 64 | 1.0 | 0.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | handbook | hermes-3-8b | PROPOSED vs NO_HANDBOOK | 64 | 2.0 | 3.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | handbook | mistral-7b | PROPOSED vs NO_HANDBOOK | 64 | 0.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | handbook | qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 64 | 0.0 | 0.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | validator, same template (no handbook) | gemma-2-9b | NO_HANDBOOK vs NEITHER | 64 | 1.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | validator, same template (no handbook) | hermes-3-8b | NO_HANDBOOK vs NEITHER | 64 | 1.0 | 3.0 | 0.625 | nan | nan | 0.004166666666666667 | False |
| free | validator, same template (no handbook) | mistral-7b | NO_HANDBOOK vs NEITHER | 64 | 5.0 | 1.0 | 0.219 | nan | nan | 0.004166666666666667 | False |
| free | validator, same template (no handbook) | qwen2.5-7b | NO_HANDBOOK vs NEITHER | 64 | 0.0 | 2.0 | 0.5 | nan | nan | 0.004166666666666667 | False |
| free | handbook, same template (no validator) | gemma-2-9b | NO_VALIDATOR vs NEITHER | 64 | 1.0 | 2.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | handbook, same template (no validator) | hermes-3-8b | NO_VALIDATOR vs NEITHER | 64 | 3.0 | 5.0 | 0.727 | nan | nan | 0.004166666666666667 | False |
| free | handbook, same template (no validator) | mistral-7b | NO_VALIDATOR vs NEITHER | 64 | 0.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| free | handbook, same template (no validator) | qwen2.5-7b | NO_VALIDATOR vs NEITHER | 64 | 0.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | evidence-only vs full | gemma-2-9b | PROPOSED vs DATA | 171 | 9.0 | 2.0 | 0.0654 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | evidence-only vs full | hermes-3-8b | PROPOSED vs DATA | 171 | 6.0 | 47.0 | 5.81e-09 | nan | nan | 0.004166666666666667 | True |
| dev+free (pooled, in scope) | evidence-only vs full | mistral-7b | PROPOSED vs DATA | 171 | 34.0 | 6.0 | 8.36e-06 | nan | nan | 0.004166666666666667 | True |
| dev+free (pooled, in scope) | evidence-only vs full | qwen2.5-7b | PROPOSED vs DATA | 171 | 6.0 | 5.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | validator | gemma-2-9b | PROPOSED vs NO_VALIDATOR | 171 | 10.0 | 0.0 | 0.00195 | nan | nan | 0.004166666666666667 | True |
| dev+free (pooled, in scope) | validator | hermes-3-8b | PROPOSED vs NO_VALIDATOR | 171 | 7.0 | 20.0 | 0.0192 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | validator | mistral-7b | PROPOSED vs NO_VALIDATOR | 171 | 28.0 | 3.0 | 4.65e-06 | nan | nan | 0.004166666666666667 | True |
| dev+free (pooled, in scope) | validator | qwen2.5-7b | PROPOSED vs NO_VALIDATOR | 171 | 7.0 | 2.0 | 0.18 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook | gemma-2-9b | PROPOSED vs NO_HANDBOOK | 171 | 1.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook | hermes-3-8b | PROPOSED vs NO_HANDBOOK | 171 | 8.0 | 18.0 | 0.0755 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook | mistral-7b | PROPOSED vs NO_HANDBOOK | 171 | 0.0 | 9.0 | 0.00391 | nan | nan | 0.004166666666666667 | True |
| dev+free (pooled, in scope) | handbook | qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 171 | 1.0 | 1.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | validator, same template (no handbook) | gemma-2-9b | NO_HANDBOOK vs NEITHER | 171 | 9.0 | 1.0 | 0.0215 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | validator, same template (no handbook) | hermes-3-8b | NO_HANDBOOK vs NEITHER | 171 | 8.0 | 7.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | validator, same template (no handbook) | mistral-7b | NO_HANDBOOK vs NEITHER | 171 | 37.0 | 2.0 | 2.84e-09 | nan | nan | 0.004166666666666667 | True |
| dev+free (pooled, in scope) | validator, same template (no handbook) | qwen2.5-7b | NO_HANDBOOK vs NEITHER | 171 | 6.0 | 3.0 | 0.508 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook, same template (no validator) | gemma-2-9b | NO_VALIDATOR vs NEITHER | 171 | 3.0 | 5.0 | 0.727 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook, same template (no validator) | hermes-3-8b | NO_VALIDATOR vs NEITHER | 171 | 17.0 | 13.0 | 0.585 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook, same template (no validator) | mistral-7b | NO_VALIDATOR vs NEITHER | 171 | 3.0 | 2.0 | 1.0 | nan | nan | 0.004166666666666667 | False |
| dev+free (pooled, in scope) | handbook, same template (no validator) | qwen2.5-7b | NO_VALIDATOR vs NEITHER | 171 | 0.0 | 2.0 | 0.5 | nan | nan | 0.004166666666666667 | False |
| manual | handbook | gemma-2-9b | PROPOSED vs NO_HANDBOOK | 30 | nan | nan | 6.1e-05 | 15.0 | 0.0 | 0.004166666666666667 | True |
| manual | handbook | hermes-3-8b | PROPOSED vs NO_HANDBOOK | 30 | nan | nan | 0.00195 | 10.0 | 0.0 | 0.004166666666666667 | True |
| manual | handbook | mistral-7b | PROPOSED vs NO_HANDBOOK | 30 | nan | nan | 0.000122 | 14.0 | 0.0 | 0.004166666666666667 | True |
| manual | handbook | qwen2.5-7b | PROPOSED vs NO_HANDBOOK | 30 | nan | nan | 0.000122 | 14.0 | 0.0 | 0.004166666666666667 | True |
| manual | RAG vs LLM-only | gemma-2-9b | RAG vs LLM | 30 | nan | nan | 0.146 | 9.0 | 3.0 | 0.004166666666666667 | False |
| manual | RAG vs LLM-only | hermes-3-8b | RAG vs LLM | 30 | nan | nan | 0.0117 | 10.0 | 1.0 | 0.004166666666666667 | False |
| manual | RAG vs LLM-only | mistral-7b | RAG vs LLM | 30 | nan | nan | 0.00342 | 12.0 | 1.0 | 0.004166666666666667 | True |
| manual | RAG vs LLM-only | qwen2.5-7b | RAG vs LLM | 30 | nan | nan | 0.302 | 10.0 | 5.0 | 0.004166666666666667 | False |
| manual | PROPOSED vs RAG | gemma-2-9b | PROPOSED vs RAG | 30 | nan | nan | 0.0391 | 8.0 | 1.0 | 0.004166666666666667 | False |
| manual | PROPOSED vs RAG | hermes-3-8b | PROPOSED vs RAG | 30 | nan | nan | 1.0 | 6.0 | 5.0 | 0.004166666666666667 | False |
| manual | PROPOSED vs RAG | mistral-7b | PROPOSED vs RAG | 30 | nan | nan | 0.0654 | 9.0 | 2.0 | 0.004166666666666667 | False |
| manual | PROPOSED vs RAG | qwen2.5-7b | PROPOSED vs RAG | 30 | nan | nan | 0.0213 | 13.0 | 3.0 | 0.004166666666666667 | False |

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
| gemma-2-9b | DATA | in scope | 64 | 90.6 | 7.8 | 0.0 |
| gemma-2-9b | DATA | out of evidence | 11 | 9.1 | 27.3 | 63.6 |
| gemma-2-9b | LLM | in scope | 64 | 14.1 | 17.2 | 59.4 |
| gemma-2-9b | LLM | out of evidence | 11 | 0.0 | 0.0 | 90.9 |
| gemma-2-9b | NEITHER | in scope | 64 | 90.6 | 9.4 | 0.0 |
| gemma-2-9b | NEITHER | out of evidence | 11 | 0.0 | 0.0 | 100.0 |
| gemma-2-9b | NO_HANDBOOK | in scope | 64 | 90.6 | 7.8 | 0.0 |
| gemma-2-9b | NO_HANDBOOK | out of evidence | 11 | 9.1 | 9.1 | 81.8 |
| gemma-2-9b | NO_VALIDATOR | in scope | 64 | 89.1 | 7.8 | 0.0 |
| gemma-2-9b | NO_VALIDATOR | out of evidence | 11 | 0.0 | 0.0 | 90.9 |
| gemma-2-9b | PROPOSED | in scope | 64 | 92.2 | 6.2 | 0.0 |
| gemma-2-9b | PROPOSED | out of evidence | 11 | 0.0 | 0.0 | 81.8 |
| gemma-2-9b | RAG | in scope | 64 | 31.2 | 23.4 | 6.2 |
| gemma-2-9b | RAG | out of evidence | 11 | 0.0 | 0.0 | 0.0 |
| hermes-3-8b | DATA | in scope | 64 | 85.9 | 14.1 | 0.0 |
| hermes-3-8b | DATA | out of evidence | 11 | 9.1 | 90.9 | 0.0 |
| hermes-3-8b | LLM | in scope | 64 | 17.2 | 71.9 | 6.2 |
| hermes-3-8b | LLM | out of evidence | 11 | 18.2 | 63.6 | 18.2 |
| hermes-3-8b | NEITHER | in scope | 64 | 65.6 | 20.3 | 14.1 |
| hermes-3-8b | NEITHER | out of evidence | 11 | 0.0 | 18.2 | 81.8 |
| hermes-3-8b | NO_HANDBOOK | in scope | 64 | 62.5 | 23.4 | 14.1 |
| hermes-3-8b | NO_HANDBOOK | out of evidence | 11 | 0.0 | 27.3 | 72.7 |
| hermes-3-8b | NO_VALIDATOR | in scope | 64 | 62.5 | 23.4 | 10.9 |
| hermes-3-8b | NO_VALIDATOR | out of evidence | 11 | 0.0 | 18.2 | 81.8 |
| hermes-3-8b | PROPOSED | in scope | 64 | 60.9 | 25.0 | 14.1 |
| hermes-3-8b | PROPOSED | out of evidence | 11 | 0.0 | 0.0 | 100.0 |
| hermes-3-8b | RAG | in scope | 64 | 15.6 | 39.1 | 1.6 |
| hermes-3-8b | RAG | out of evidence | 11 | 0.0 | 9.1 | 36.4 |
| mistral-7b | DATA | in scope | 64 | 70.3 | 25.0 | 0.0 |
| mistral-7b | DATA | out of evidence | 11 | 9.1 | 72.7 | 0.0 |
| mistral-7b | LLM | in scope | 64 | 18.8 | 29.7 | 1.6 |
| mistral-7b | LLM | out of evidence | 11 | 0.0 | 9.1 | 0.0 |
| mistral-7b | NEITHER | in scope | 64 | 76.6 | 23.4 | 0.0 |
| mistral-7b | NEITHER | out of evidence | 11 | 9.1 | 81.8 | 9.1 |
| mistral-7b | NO_HANDBOOK | in scope | 64 | 82.8 | 12.5 | 0.0 |
| mistral-7b | NO_HANDBOOK | out of evidence | 11 | 0.0 | 63.6 | 18.2 |
| mistral-7b | NO_VALIDATOR | in scope | 64 | 75.0 | 23.4 | 0.0 |
| mistral-7b | NO_VALIDATOR | out of evidence | 11 | 0.0 | 63.6 | 18.2 |
| mistral-7b | PROPOSED | in scope | 64 | 81.2 | 15.6 | 0.0 |
| mistral-7b | PROPOSED | out of evidence | 11 | 0.0 | 72.7 | 9.1 |
| mistral-7b | RAG | in scope | 64 | 15.6 | 37.5 | 1.6 |
| mistral-7b | RAG | out of evidence | 11 | 0.0 | 0.0 | 0.0 |
| qwen2.5-7b | DATA | in scope | 64 | 84.4 | 14.1 | 1.6 |
| qwen2.5-7b | DATA | out of evidence | 11 | 0.0 | 36.4 | 45.5 |
| qwen2.5-7b | LLM | in scope | 64 | 31.2 | 17.2 | 7.8 |
| qwen2.5-7b | LLM | out of evidence | 11 | 0.0 | 0.0 | 9.1 |
| qwen2.5-7b | NEITHER | in scope | 64 | 84.4 | 14.1 | 1.6 |
| qwen2.5-7b | NEITHER | out of evidence | 11 | 0.0 | 54.5 | 45.5 |
| qwen2.5-7b | NO_HANDBOOK | in scope | 64 | 81.2 | 12.5 | 4.7 |
| qwen2.5-7b | NO_HANDBOOK | out of evidence | 11 | 0.0 | 18.2 | 81.8 |
| qwen2.5-7b | NO_VALIDATOR | in scope | 64 | 82.8 | 15.6 | 1.6 |
| qwen2.5-7b | NO_VALIDATOR | out of evidence | 11 | 0.0 | 0.0 | 100.0 |
| qwen2.5-7b | PROPOSED | in scope | 64 | 81.2 | 14.1 | 4.7 |
| qwen2.5-7b | PROPOSED | out of evidence | 11 | 0.0 | 0.0 | 100.0 |
| qwen2.5-7b | RAG | in scope | 64 | 34.4 | 26.6 | 12.5 |
| qwen2.5-7b | RAG | out of evidence | 11 | 0.0 | 0.0 | 0.0 |
