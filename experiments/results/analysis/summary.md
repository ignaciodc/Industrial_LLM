### Accuracy, dev set

| model        | mode         |   n |   correct_% | ci95          |   wrong_% |   abstain_% |   unparsed_% |
|:-------------|:-------------|----:|------------:|:--------------|----------:|------------:|-------------:|
| gemma-2-9b   | DATA         | 107 |        91.6 | [84.8, 95.5]  |       8.4 |         0   |          0   |
| gemma-2-9b   | LLM          | 107 |         9.3 | [5.2, 16.4]   |      25.2 |        65.4 |          0   |
| gemma-2-9b   | NO_HANDBOOK  | 107 |        98.1 | [93.4, 99.5]  |       1.9 |         0   |          0   |
| gemma-2-9b   | NO_VALIDATOR | 107 |        91.6 | [84.8, 95.5]  |       6.5 |         0   |          1.9 |
| gemma-2-9b   | PROPOSED     | 107 |        97.2 | [92.1, 99.0]  |       2.8 |         0   |          0   |
| gemma-2-9b   | RAG          | 107 |        40.2 | [31.4, 49.7]  |      12.1 |         0.9 |         46.7 |
| llama-3.1-8b | DATA         | 107 |        86   | [78.2, 91.3]  |      14   |         0   |          0   |
| llama-3.1-8b | LLM          | 107 |        10.3 | [5.8, 17.5]   |      89.7 |         0   |          0   |
| llama-3.1-8b | NO_HANDBOOK  | 107 |        70.1 | [60.8, 77.9]  |      15   |        15   |          0   |
| llama-3.1-8b | NO_VALIDATOR | 107 |        73.8 | [64.8, 81.2]  |       9.3 |         2.8 |         14   |
| llama-3.1-8b | PROPOSED     | 107 |        63.6 | [54.1, 72.1]  |       9.3 |        16.8 |         10.3 |
| llama-3.1-8b | RAG          | 107 |        19.6 | [13.2, 28.1]  |      22.4 |         2.8 |         55.1 |
| mistral-7b   | DATA         | 107 |        72   | [62.8, 79.6]  |      26.2 |         0   |          1.9 |
| mistral-7b   | LLM          | 107 |        11.2 | [6.5, 18.6]   |      50.5 |         2.8 |         35.5 |
| mistral-7b   | NO_HANDBOOK  | 107 |        98.1 | [93.4, 99.5]  |       1.9 |         0   |          0   |
| mistral-7b   | NO_VALIDATOR | 107 |        70.1 | [60.8, 77.9]  |      29.9 |         0   |          0   |
| mistral-7b   | PROPOSED     | 107 |        90.7 | [83.6, 94.8]  |       9.3 |         0   |          0   |
| mistral-7b   | RAG          | 107 |        13.1 | [8.0, 20.8]   |      39.3 |         0   |         47.7 |
| none         | TOOL         | 107 |       100   | [96.5, 100.0] |       0   |         0   |          0   |
| qwen2.5-7b   | DATA         | 107 |        88.8 | [81.4, 93.5]  |      11.2 |         0   |          0   |
| qwen2.5-7b   | LLM          | 107 |        41.1 | [32.3, 50.6]  |      13.1 |        24.3 |         21.5 |
| qwen2.5-7b   | NO_HANDBOOK  | 107 |        90.7 | [83.6, 94.8]  |       9.3 |         0   |          0   |
| qwen2.5-7b   | NO_VALIDATOR | 107 |        86   | [78.2, 91.3]  |      13.1 |         0.9 |          0   |
| qwen2.5-7b   | PROPOSED     | 107 |        91.6 | [84.8, 95.5]  |       8.4 |         0   |          0   |
| qwen2.5-7b   | RAG          | 107 |        41.1 | [32.3, 50.6]  |      16.8 |         5.6 |         36.4 |

### Paired tests PROPOSED vs other modes, dev set

| model        | contrast                 |   n_pairs |   only_PROPOSED |   only_DATA |   p_exact_mcnemar |   only_LLM |   only_NO_HANDBOOK |   only_NO_VALIDATOR |   only_RAG |   bonferroni_threshold | significant_after_bonferroni   |
|:-------------|:-------------------------|----------:|----------------:|------------:|------------------:|-----------:|-------------------:|--------------------:|-----------:|-----------------------:|:-------------------------------|
| gemma-2-9b   | PROPOSED vs DATA         |       107 |               6 |           0 |          0.0312   |        nan |                nan |                 nan |        nan |                 0.0025 | False                          |
| llama-3.1-8b | PROPOSED vs DATA         |       107 |               5 |          29 |          3.86e-05 |        nan |                nan |                 nan |        nan |                 0.0025 | True                           |
| mistral-7b   | PROPOSED vs DATA         |       107 |              26 |           6 |          0.000535 |        nan |                nan |                 nan |        nan |                 0.0025 | True                           |
| qwen2.5-7b   | PROPOSED vs DATA         |       107 |               7 |           4 |          0.549    |        nan |                nan |                 nan |        nan |                 0.0025 | False                          |
| gemma-2-9b   | PROPOSED vs LLM          |       107 |              94 |         nan |          1.01e-28 |          0 |                nan |                 nan |        nan |                 0.0025 | True                           |
| llama-3.1-8b | PROPOSED vs LLM          |       107 |              63 |         nan |          4.47e-13 |          6 |                nan |                 nan |        nan |                 0.0025 | True                           |
| mistral-7b   | PROPOSED vs LLM          |       107 |              86 |         nan |          1.14e-24 |          1 |                nan |                 nan |        nan |                 0.0025 | True                           |
| qwen2.5-7b   | PROPOSED vs LLM          |       107 |              54 |         nan |          1.11e-16 |          0 |                nan |                 nan |        nan |                 0.0025 | True                           |
| gemma-2-9b   | PROPOSED vs NO_HANDBOOK  |       107 |               0 |         nan |          1        |        nan |                  1 |                 nan |        nan |                 0.0025 | False                          |
| llama-3.1-8b | PROPOSED vs NO_HANDBOOK  |       107 |               7 |         nan |          0.189    |        nan |                 14 |                 nan |        nan |                 0.0025 | False                          |
| mistral-7b   | PROPOSED vs NO_HANDBOOK  |       107 |               0 |         nan |          0.00781  |        nan |                  8 |                 nan |        nan |                 0.0025 | False                          |
| qwen2.5-7b   | PROPOSED vs NO_HANDBOOK  |       107 |               2 |         nan |          1        |        nan |                  1 |                 nan |        nan |                 0.0025 | False                          |
| gemma-2-9b   | PROPOSED vs NO_VALIDATOR |       107 |               6 |         nan |          0.0312   |        nan |                nan |                   0 |        nan |                 0.0025 | False                          |
| llama-3.1-8b | PROPOSED vs NO_VALIDATOR |       107 |               5 |         nan |          0.0266   |        nan |                nan |                  16 |        nan |                 0.0025 | False                          |
| mistral-7b   | PROPOSED vs NO_VALIDATOR |       107 |              24 |         nan |          1.05e-05 |        nan |                nan |                   2 |        nan |                 0.0025 | True                           |
| qwen2.5-7b   | PROPOSED vs NO_VALIDATOR |       107 |               7 |         nan |          0.0703   |        nan |                nan |                   1 |        nan |                 0.0025 | False                          |
| gemma-2-9b   | PROPOSED vs RAG          |       107 |              61 |         nan |          8.67e-19 |        nan |                nan |                 nan |          0 |                 0.0025 | True                           |
| llama-3.1-8b | PROPOSED vs RAG          |       107 |              49 |         nan |          1.18e-12 |        nan |                nan |                 nan |          2 |                 0.0025 | True                           |
| mistral-7b   | PROPOSED vs RAG          |       107 |              84 |         nan |          4.45e-24 |        nan |                nan |                 nan |          1 |                 0.0025 | True                           |
| qwen2.5-7b   | PROPOSED vs RAG          |       107 |              54 |         nan |          1.11e-16 |        nan |                nan |                 nan |          0 |                 0.0025 | True                           |

### Accuracy, free set

| model        | mode         |   n |   correct_% | ci95         |   wrong_% |   abstain_% |   unparsed_% |
|:-------------|:-------------|----:|------------:|:-------------|----------:|------------:|-------------:|
| gemma-2-9b   | DATA         |  75 |        78.7 | [68.1, 86.4] |      10.7 |        10.7 |          0   |
| gemma-2-9b   | LLM          |  75 |        12   | [6.4, 21.3]  |      14.7 |        64   |          9.3 |
| gemma-2-9b   | NO_HANDBOOK  |  75 |        78.7 | [68.1, 86.4] |       8   |        12   |          1.3 |
| gemma-2-9b   | NO_VALIDATOR |  75 |        76   | [65.2, 84.2] |       6.7 |        14.7 |          2.7 |
| gemma-2-9b   | PROPOSED     |  75 |        78.7 | [68.1, 86.4] |       5.3 |        12   |          4   |
| gemma-2-9b   | RAG          |  75 |        26.7 | [18.0, 37.6] |      20   |         5.3 |         48   |
| llama-3.1-8b | DATA         |  75 |        73.3 | [62.4, 82.0] |      26.7 |         0   |          0   |
| llama-3.1-8b | LLM          |  75 |        17.3 | [10.4, 27.4] |      70.7 |         8   |          4   |
| llama-3.1-8b | NO_HANDBOOK  |  75 |        53.3 | [42.2, 64.2] |      22.7 |        24   |          0   |
| llama-3.1-8b | NO_VALIDATOR |  75 |        60   | [48.7, 70.3] |      17.3 |        21.3 |          1.3 |
| llama-3.1-8b | PROPOSED     |  75 |        50.7 | [39.6, 61.7] |      20   |        28   |          1.3 |
| llama-3.1-8b | RAG          |  75 |        13.3 | [7.4, 22.8]  |      34.7 |         6.7 |         45.3 |
| mistral-7b   | DATA         |  75 |        62.7 | [51.4, 72.7] |      32   |         0   |          5.3 |
| mistral-7b   | LLM          |  75 |        16   | [9.4, 25.9]  |      26.7 |         1.3 |         56   |
| mistral-7b   | NO_HANDBOOK  |  75 |        70.7 | [59.6, 79.8] |      20   |         2.7 |          6.7 |
| mistral-7b   | NO_VALIDATOR |  75 |        64   | [52.7, 73.9] |      29.3 |         2.7 |          4   |
| mistral-7b   | PROPOSED     |  75 |        69.3 | [58.2, 78.6] |      22.7 |         1.3 |          6.7 |
| mistral-7b   | RAG          |  75 |        14.7 | [8.4, 24.4]  |      32   |         1.3 |         52   |
| none         | TOOL         |  75 |        85.3 | [75.6, 91.6] |       0   |        14.7 |          0   |
| qwen2.5-7b   | DATA         |  75 |        73.3 | [62.4, 82.0] |      17.3 |         6.7 |          2.7 |
| qwen2.5-7b   | LLM          |  75 |        26.7 | [18.0, 37.6] |      14.7 |         8   |         50.7 |
| qwen2.5-7b   | NO_HANDBOOK  |  75 |        69.3 | [58.2, 78.6] |      13.3 |        16   |          1.3 |
| qwen2.5-7b   | NO_VALIDATOR |  75 |        70.7 | [59.6, 79.8] |      12   |        16   |          1.3 |
| qwen2.5-7b   | PROPOSED     |  75 |        69.3 | [58.2, 78.6] |      12   |        18.7 |          0   |
| qwen2.5-7b   | RAG          |  75 |        29.3 | [20.2, 40.4] |      22.7 |        10.7 |         37.3 |

### Paired tests PROPOSED vs other modes, free set

| model        | contrast                 |   n_pairs |   only_PROPOSED |   only_DATA |   p_exact_mcnemar |   only_LLM |   only_NO_HANDBOOK |   only_NO_VALIDATOR |   only_RAG |   bonferroni_threshold | significant_after_bonferroni   |
|:-------------|:-------------------------|----------:|----------------:|------------:|------------------:|-----------:|-------------------:|--------------------:|-----------:|-----------------------:|:-------------------------------|
| gemma-2-9b   | PROPOSED vs DATA         |        75 |               3 |           3 |          1        |        nan |                nan |                 nan |        nan |                 0.0025 | False                          |
| llama-3.1-8b | PROPOSED vs DATA         |        75 |               3 |          20 |          0.000488 |        nan |                nan |                 nan |        nan |                 0.0025 | True                           |
| mistral-7b   | PROPOSED vs DATA         |        75 |               7 |           2 |          0.18     |        nan |                nan |                 nan |        nan |                 0.0025 | False                          |
| qwen2.5-7b   | PROPOSED vs DATA         |        75 |               0 |           3 |          0.25     |        nan |                nan |                 nan |        nan |                 0.0025 | False                          |
| gemma-2-9b   | PROPOSED vs LLM          |        75 |              50 |         nan |          1.78e-15 |          0 |                nan |                 nan |        nan |                 0.0025 | True                           |
| llama-3.1-8b | PROPOSED vs LLM          |        75 |              33 |         nan |          0.000112 |          8 |                nan |                 nan |        nan |                 0.0025 | True                           |
| mistral-7b   | PROPOSED vs LLM          |        75 |              43 |         nan |          4.62e-10 |          3 |                nan |                 nan |        nan |                 0.0025 | True                           |
| qwen2.5-7b   | PROPOSED vs LLM          |        75 |              32 |         nan |          4.66e-10 |          0 |                nan |                 nan |        nan |                 0.0025 | True                           |
| gemma-2-9b   | PROPOSED vs NO_HANDBOOK  |        75 |               1 |         nan |          1        |        nan |                  1 |                 nan |        nan |                 0.0025 | False                          |
| llama-3.1-8b | PROPOSED vs NO_HANDBOOK  |        75 |               1 |         nan |          0.625    |        nan |                  3 |                 nan |        nan |                 0.0025 | False                          |
| mistral-7b   | PROPOSED vs NO_HANDBOOK  |        75 |               0 |         nan |          1        |        nan |                  1 |                 nan |        nan |                 0.0025 | False                          |
| qwen2.5-7b   | PROPOSED vs NO_HANDBOOK  |        75 |               0 |         nan |          1        |        nan |                  0 |                 nan |        nan |                 0.0025 | False                          |
| gemma-2-9b   | PROPOSED vs NO_VALIDATOR |        75 |               2 |         nan |          0.5      |        nan |                nan |                   0 |        nan |                 0.0025 | False                          |
| llama-3.1-8b | PROPOSED vs NO_VALIDATOR |        75 |               2 |         nan |          0.0654   |        nan |                nan |                   9 |        nan |                 0.0025 | False                          |
| mistral-7b   | PROPOSED vs NO_VALIDATOR |        75 |               5 |         nan |          0.219    |        nan |                nan |                   1 |        nan |                 0.0025 | False                          |
| qwen2.5-7b   | PROPOSED vs NO_VALIDATOR |        75 |               1 |         nan |          1        |        nan |                nan |                   2 |        nan |                 0.0025 | False                          |
| gemma-2-9b   | PROPOSED vs RAG          |        75 |              42 |         nan |          8.65e-10 |        nan |                nan |                 nan |          3 |                 0.0025 | True                           |
| llama-3.1-8b | PROPOSED vs RAG          |        75 |              32 |         nan |          1.94e-06 |        nan |                nan |                 nan |          4 |                 0.0025 | True                           |
| mistral-7b   | PROPOSED vs RAG          |        75 |              42 |         nan |          1e-11    |        nan |                nan |                 nan |          1 |                 0.0025 | True                           |
| qwen2.5-7b   | PROPOSED vs RAG          |        75 |              32 |         nan |          6.94e-08 |        nan |                nan |                 nan |          2 |                 0.0025 | True                           |

### Accuracy, manual set

| model        | mode         |   n |   correct_% | ci95         |   wrong_% |   abstain_% |   unparsed_% |
|:-------------|:-------------|----:|------------:|:-------------|----------:|------------:|-------------:|
| gemma-2-9b   | DATA         |  30 |        16.7 | [7.3, 33.6]  |       0   |        83.3 |            0 |
| gemma-2-9b   | LLM          |  30 |        30   | [16.7, 47.9] |      63.3 |         6.7 |            0 |
| gemma-2-9b   | NO_HANDBOOK  |  30 |        23.3 | [11.8, 40.9] |      40   |        36.7 |            0 |
| gemma-2-9b   | NO_VALIDATOR |  30 |        73.3 | [55.6, 85.8] |      26.7 |         0   |            0 |
| gemma-2-9b   | PROPOSED     |  30 |        73.3 | [55.6, 85.8] |      26.7 |         0   |            0 |
| gemma-2-9b   | RAG          |  30 |        50   | [33.2, 66.8] |      46.7 |         3.3 |            0 |
| llama-3.1-8b | DATA         |  30 |        16.7 | [7.3, 33.6]  |       0   |        83.3 |            0 |
| llama-3.1-8b | LLM          |  30 |        16.7 | [7.3, 33.6]  |      80   |         3.3 |            0 |
| llama-3.1-8b | NO_HANDBOOK  |  30 |        16.7 | [7.3, 33.6]  |      10   |        73.3 |            0 |
| llama-3.1-8b | NO_VALIDATOR |  30 |        50   | [33.2, 66.8] |       6.7 |        43.3 |            0 |
| llama-3.1-8b | PROPOSED     |  30 |        50   | [33.2, 66.8] |      10   |        40   |            0 |
| llama-3.1-8b | RAG          |  30 |        46.7 | [30.2, 63.9] |      53.3 |         0   |            0 |
| mistral-7b   | DATA         |  30 |        36.7 | [21.9, 54.5] |      63.3 |         0   |            0 |
| mistral-7b   | LLM          |  30 |        16.7 | [7.3, 33.6]  |      76.7 |         6.7 |            0 |
| mistral-7b   | NO_HANDBOOK  |  30 |        30   | [16.7, 47.9] |      60   |        10   |            0 |
| mistral-7b   | NO_VALIDATOR |  30 |        76.7 | [59.1, 88.2] |      20   |         3.3 |            0 |
| mistral-7b   | PROPOSED     |  30 |        76.7 | [59.1, 88.2] |      20   |         3.3 |            0 |
| mistral-7b   | RAG          |  30 |        46.7 | [30.2, 63.9] |      53.3 |         0   |            0 |
| qwen2.5-7b   | DATA         |  30 |        23.3 | [11.8, 40.9] |       0   |        76.7 |            0 |
| qwen2.5-7b   | LLM          |  30 |        26.7 | [14.2, 44.4] |      70   |         3.3 |            0 |
| qwen2.5-7b   | NO_HANDBOOK  |  30 |        30   | [16.7, 47.9] |      13.3 |        56.7 |            0 |
| qwen2.5-7b   | NO_VALIDATOR |  30 |        73.3 | [55.6, 85.8] |      10   |        16.7 |            0 |
| qwen2.5-7b   | PROPOSED     |  30 |        76.7 | [59.1, 88.2] |      10   |        13.3 |            0 |
| qwen2.5-7b   | RAG          |  30 |        40   | [24.6, 57.7] |      60   |         0   |            0 |

### Paired tests PROPOSED vs other modes, manual set

| model        | contrast                 |   n_pairs |   only_PROPOSED |   only_DATA |   p_exact_mcnemar |   only_LLM |   only_NO_HANDBOOK |   only_NO_VALIDATOR |   only_RAG |   bonferroni_threshold | significant_after_bonferroni   |
|:-------------|:-------------------------|----------:|----------------:|------------:|------------------:|-----------:|-------------------:|--------------------:|-----------:|-----------------------:|:-------------------------------|
| gemma-2-9b   | PROPOSED vs DATA         |        30 |              17 |           0 |          1.53e-05 |        nan |                nan |                 nan |        nan |                 0.0025 | True                           |
| llama-3.1-8b | PROPOSED vs DATA         |        30 |              10 |           0 |          0.00195  |        nan |                nan |                 nan |        nan |                 0.0025 | True                           |
| mistral-7b   | PROPOSED vs DATA         |        30 |              12 |           0 |          0.000488 |        nan |                nan |                 nan |        nan |                 0.0025 | True                           |
| qwen2.5-7b   | PROPOSED vs DATA         |        30 |              16 |           0 |          3.05e-05 |        nan |                nan |                 nan |        nan |                 0.0025 | True                           |
| gemma-2-9b   | PROPOSED vs LLM          |        30 |              13 |         nan |          0.000244 |          0 |                nan |                 nan |        nan |                 0.0025 | True                           |
| llama-3.1-8b | PROPOSED vs LLM          |        30 |              13 |         nan |          0.0213   |          3 |                nan |                 nan |        nan |                 0.0025 | False                          |
| mistral-7b   | PROPOSED vs LLM          |        30 |              18 |         nan |          7.63e-06 |          0 |                nan |                 nan |        nan |                 0.0025 | True                           |
| qwen2.5-7b   | PROPOSED vs LLM          |        30 |              15 |         nan |          6.1e-05  |          0 |                nan |                 nan |        nan |                 0.0025 | True                           |
| gemma-2-9b   | PROPOSED vs NO_HANDBOOK  |        30 |              15 |         nan |          6.1e-05  |        nan |                  0 |                 nan |        nan |                 0.0025 | True                           |
| llama-3.1-8b | PROPOSED vs NO_HANDBOOK  |        30 |              10 |         nan |          0.00195  |        nan |                  0 |                 nan |        nan |                 0.0025 | True                           |
| mistral-7b   | PROPOSED vs NO_HANDBOOK  |        30 |              14 |         nan |          0.000122 |        nan |                  0 |                 nan |        nan |                 0.0025 | True                           |
| qwen2.5-7b   | PROPOSED vs NO_HANDBOOK  |        30 |              14 |         nan |          0.000122 |        nan |                  0 |                 nan |        nan |                 0.0025 | True                           |
| gemma-2-9b   | PROPOSED vs NO_VALIDATOR |        30 |               0 |         nan |          1        |        nan |                nan |                   0 |        nan |                 0.0025 | False                          |
| llama-3.1-8b | PROPOSED vs NO_VALIDATOR |        30 |               1 |         nan |          1        |        nan |                nan |                   1 |        nan |                 0.0025 | False                          |
| mistral-7b   | PROPOSED vs NO_VALIDATOR |        30 |               0 |         nan |          1        |        nan |                nan |                   0 |        nan |                 0.0025 | False                          |
| qwen2.5-7b   | PROPOSED vs NO_VALIDATOR |        30 |               1 |         nan |          1        |        nan |                nan |                   0 |        nan |                 0.0025 | False                          |
| gemma-2-9b   | PROPOSED vs RAG          |        30 |               8 |         nan |          0.0391   |        nan |                nan |                 nan |          1 |                 0.0025 | False                          |
| llama-3.1-8b | PROPOSED vs RAG          |        30 |               6 |         nan |          1        |        nan |                nan |                 nan |          5 |                 0.0025 | False                          |
| mistral-7b   | PROPOSED vs RAG          |        30 |              11 |         nan |          0.0225   |        nan |                nan |                 nan |          2 |                 0.0025 | False                          |
| qwen2.5-7b   | PROPOSED vs RAG          |        30 |              13 |         nan |          0.00739  |        nan |                nan |                 nan |          2 |                 0.0025 | False                          |

### Component contrasts (Bonferroni family of 12 = 4 models x 3 components, per row group)

| set                         | component             | model        | contrast                 |   n_pairs |   only_PROPOSED |   only_other |   p_exact_mcnemar |   only_first |   only_second |   bonferroni_threshold | significant_after_bonferroni   |
|:----------------------------|:----------------------|:-------------|:-------------------------|----------:|----------------:|-------------:|------------------:|-------------:|--------------:|-----------------------:|:-------------------------------|
| dev                         | evidence-only vs full | gemma-2-9b   | PROPOSED vs DATA         |       107 |               6 |            0 |          0.0312   |          nan |           nan |             0.00416667 | False                          |
| dev                         | evidence-only vs full | llama-3.1-8b | PROPOSED vs DATA         |       107 |               5 |           29 |          3.86e-05 |          nan |           nan |             0.00416667 | True                           |
| dev                         | evidence-only vs full | mistral-7b   | PROPOSED vs DATA         |       107 |              26 |            6 |          0.000535 |          nan |           nan |             0.00416667 | True                           |
| dev                         | evidence-only vs full | qwen2.5-7b   | PROPOSED vs DATA         |       107 |               7 |            4 |          0.549    |          nan |           nan |             0.00416667 | False                          |
| dev                         | validator             | gemma-2-9b   | PROPOSED vs NO_VALIDATOR |       107 |               6 |            0 |          0.0312   |          nan |           nan |             0.00416667 | False                          |
| dev                         | validator             | llama-3.1-8b | PROPOSED vs NO_VALIDATOR |       107 |               5 |           16 |          0.0266   |          nan |           nan |             0.00416667 | False                          |
| dev                         | validator             | mistral-7b   | PROPOSED vs NO_VALIDATOR |       107 |              24 |            2 |          1.05e-05 |          nan |           nan |             0.00416667 | True                           |
| dev                         | validator             | qwen2.5-7b   | PROPOSED vs NO_VALIDATOR |       107 |               7 |            1 |          0.0703   |          nan |           nan |             0.00416667 | False                          |
| dev                         | handbook              | gemma-2-9b   | PROPOSED vs NO_HANDBOOK  |       107 |               0 |            1 |          1        |          nan |           nan |             0.00416667 | False                          |
| dev                         | handbook              | llama-3.1-8b | PROPOSED vs NO_HANDBOOK  |       107 |               7 |           14 |          0.189    |          nan |           nan |             0.00416667 | False                          |
| dev                         | handbook              | mistral-7b   | PROPOSED vs NO_HANDBOOK  |       107 |               0 |            8 |          0.00781  |          nan |           nan |             0.00416667 | False                          |
| dev                         | handbook              | qwen2.5-7b   | PROPOSED vs NO_HANDBOOK  |       107 |               2 |            1 |          1        |          nan |           nan |             0.00416667 | False                          |
| free                        | evidence-only vs full | gemma-2-9b   | PROPOSED vs DATA         |        64 |               3 |            2 |          1        |          nan |           nan |             0.00416667 | False                          |
| free                        | evidence-only vs full | llama-3.1-8b | PROPOSED vs DATA         |        64 |               3 |           19 |          0.000855 |          nan |           nan |             0.00416667 | True                           |
| free                        | evidence-only vs full | mistral-7b   | PROPOSED vs DATA         |        64 |               7 |            1 |          0.0703   |          nan |           nan |             0.00416667 | False                          |
| free                        | evidence-only vs full | qwen2.5-7b   | PROPOSED vs DATA         |        64 |               0 |            3 |          0.25     |          nan |           nan |             0.00416667 | False                          |
| free                        | validator             | gemma-2-9b   | PROPOSED vs NO_VALIDATOR |        64 |               2 |            0 |          0.5      |          nan |           nan |             0.00416667 | False                          |
| free                        | validator             | llama-3.1-8b | PROPOSED vs NO_VALIDATOR |        64 |               2 |            9 |          0.0654   |          nan |           nan |             0.00416667 | False                          |
| free                        | validator             | mistral-7b   | PROPOSED vs NO_VALIDATOR |        64 |               5 |            1 |          0.219    |          nan |           nan |             0.00416667 | False                          |
| free                        | validator             | qwen2.5-7b   | PROPOSED vs NO_VALIDATOR |        64 |               1 |            2 |          1        |          nan |           nan |             0.00416667 | False                          |
| free                        | handbook              | gemma-2-9b   | PROPOSED vs NO_HANDBOOK  |        64 |               1 |            0 |          1        |          nan |           nan |             0.00416667 | False                          |
| free                        | handbook              | llama-3.1-8b | PROPOSED vs NO_HANDBOOK  |        64 |               1 |            3 |          0.625    |          nan |           nan |             0.00416667 | False                          |
| free                        | handbook              | mistral-7b   | PROPOSED vs NO_HANDBOOK  |        64 |               0 |            1 |          1        |          nan |           nan |             0.00416667 | False                          |
| free                        | handbook              | qwen2.5-7b   | PROPOSED vs NO_HANDBOOK  |        64 |               0 |            0 |          1        |          nan |           nan |             0.00416667 | False                          |
| dev+free (pooled, in scope) | evidence-only vs full | gemma-2-9b   | PROPOSED vs DATA         |       171 |               9 |            2 |          0.0654   |          nan |           nan |             0.00416667 | False                          |
| dev+free (pooled, in scope) | evidence-only vs full | llama-3.1-8b | PROPOSED vs DATA         |       171 |               8 |           48 |          4.69e-08 |          nan |           nan |             0.00416667 | True                           |
| dev+free (pooled, in scope) | evidence-only vs full | mistral-7b   | PROPOSED vs DATA         |       171 |              33 |            7 |          4.23e-05 |          nan |           nan |             0.00416667 | True                           |
| dev+free (pooled, in scope) | evidence-only vs full | qwen2.5-7b   | PROPOSED vs DATA         |       171 |               7 |            7 |          1        |          nan |           nan |             0.00416667 | False                          |
| dev+free (pooled, in scope) | validator             | gemma-2-9b   | PROPOSED vs NO_VALIDATOR |       171 |               8 |            0 |          0.00781  |          nan |           nan |             0.00416667 | False                          |
| dev+free (pooled, in scope) | validator             | llama-3.1-8b | PROPOSED vs NO_VALIDATOR |       171 |               7 |           25 |          0.0021   |          nan |           nan |             0.00416667 | True                           |
| dev+free (pooled, in scope) | validator             | mistral-7b   | PROPOSED vs NO_VALIDATOR |       171 |              29 |            3 |          2.56e-06 |          nan |           nan |             0.00416667 | True                           |
| dev+free (pooled, in scope) | validator             | qwen2.5-7b   | PROPOSED vs NO_VALIDATOR |       171 |               8 |            3 |          0.227    |          nan |           nan |             0.00416667 | False                          |
| dev+free (pooled, in scope) | handbook              | gemma-2-9b   | PROPOSED vs NO_HANDBOOK  |       171 |               1 |            1 |          1        |          nan |           nan |             0.00416667 | False                          |
| dev+free (pooled, in scope) | handbook              | llama-3.1-8b | PROPOSED vs NO_HANDBOOK  |       171 |               8 |           17 |          0.108    |          nan |           nan |             0.00416667 | False                          |
| dev+free (pooled, in scope) | handbook              | mistral-7b   | PROPOSED vs NO_HANDBOOK  |       171 |               0 |            9 |          0.00391  |          nan |           nan |             0.00416667 | True                           |
| dev+free (pooled, in scope) | handbook              | qwen2.5-7b   | PROPOSED vs NO_HANDBOOK  |       171 |               2 |            1 |          1        |          nan |           nan |             0.00416667 | False                          |
| manual                      | handbook              | gemma-2-9b   | PROPOSED vs NO_HANDBOOK  |        30 |             nan |          nan |          6.1e-05  |           15 |             0 |             0.00416667 | True                           |
| manual                      | handbook              | llama-3.1-8b | PROPOSED vs NO_HANDBOOK  |        30 |             nan |          nan |          0.00195  |           10 |             0 |             0.00416667 | True                           |
| manual                      | handbook              | mistral-7b   | PROPOSED vs NO_HANDBOOK  |        30 |             nan |          nan |          0.000122 |           14 |             0 |             0.00416667 | True                           |
| manual                      | handbook              | qwen2.5-7b   | PROPOSED vs NO_HANDBOOK  |        30 |             nan |          nan |          0.000122 |           14 |             0 |             0.00416667 | True                           |
| manual                      | RAG vs LLM-only       | gemma-2-9b   | RAG vs LLM               |        30 |             nan |          nan |          0.146    |            9 |             3 |             0.00416667 | False                          |
| manual                      | RAG vs LLM-only       | llama-3.1-8b | RAG vs LLM               |        30 |             nan |          nan |          0.0117   |           10 |             1 |             0.00416667 | False                          |
| manual                      | RAG vs LLM-only       | mistral-7b   | RAG vs LLM               |        30 |             nan |          nan |          0.0225   |           11 |             2 |             0.00416667 | False                          |
| manual                      | RAG vs LLM-only       | qwen2.5-7b   | RAG vs LLM               |        30 |             nan |          nan |          0.424    |            9 |             5 |             0.00416667 | False                          |
| manual                      | PROPOSED vs RAG       | gemma-2-9b   | PROPOSED vs RAG          |        30 |             nan |          nan |          0.0391   |            8 |             1 |             0.00416667 | False                          |
| manual                      | PROPOSED vs RAG       | llama-3.1-8b | PROPOSED vs RAG          |        30 |             nan |          nan |          1        |            6 |             5 |             0.00416667 | False                          |
| manual                      | PROPOSED vs RAG       | mistral-7b   | PROPOSED vs RAG          |        30 |             nan |          nan |          0.0225   |           11 |             2 |             0.00416667 | False                          |
| manual                      | PROPOSED vs RAG       | qwen2.5-7b   | PROPOSED vs RAG          |        30 |             nan |          nan |          0.00739  |           13 |             2 |             0.00416667 | False                          |

### Majority-class baselines on Yes/No questions

| set   | category      |   n_yes_no |   expected_yes |   always_No_% |   always_Yes_% |
|:------|:--------------|-----------:|---------------:|--------------:|---------------:|
| dev   | false_premise |          7 |              0 |         100   |            0   |
| dev   | hypothesis    |         48 |             11 |          77.1 |           22.9 |
| dev   | ALL           |         55 |             11 |          80   |           20   |
| free  | hypothesis    |         25 |             10 |          60   |           40   |
| free  | premise       |          5 |              1 |          80   |           20   |
| free  | ALL           |         30 |             11 |          63.3 |           36.7 |

### Free set split by scope

| model        | mode         | scope           |   n |   correct_% |   wrong_% |   abstain_% |
|:-------------|:-------------|:----------------|----:|------------:|----------:|------------:|
| gemma-2-9b   | DATA         | in scope        |  64 |        90.6 |       9.4 |         0   |
| gemma-2-9b   | DATA         | out of evidence |  11 |         9.1 |      18.2 |        72.7 |
| gemma-2-9b   | LLM          | in scope        |  64 |        14.1 |      17.2 |        59.4 |
| gemma-2-9b   | LLM          | out of evidence |  11 |         0   |       0   |        90.9 |
| gemma-2-9b   | NO_HANDBOOK  | in scope        |  64 |        90.6 |       7.8 |         0   |
| gemma-2-9b   | NO_HANDBOOK  | out of evidence |  11 |         9.1 |       9.1 |        81.8 |
| gemma-2-9b   | NO_VALIDATOR | in scope        |  64 |        89.1 |       7.8 |         0   |
| gemma-2-9b   | NO_VALIDATOR | out of evidence |  11 |         0   |       0   |       100   |
| gemma-2-9b   | PROPOSED     | in scope        |  64 |        92.2 |       6.2 |         0   |
| gemma-2-9b   | PROPOSED     | out of evidence |  11 |         0   |       0   |        81.8 |
| gemma-2-9b   | RAG          | in scope        |  64 |        31.2 |      23.4 |         6.2 |
| gemma-2-9b   | RAG          | out of evidence |  11 |         0   |       0   |         0   |
| llama-3.1-8b | DATA         | in scope        |  64 |        84.4 |      15.6 |         0   |
| llama-3.1-8b | DATA         | out of evidence |  11 |         9.1 |      90.9 |         0   |
| llama-3.1-8b | LLM          | in scope        |  64 |        17.2 |      71.9 |         6.2 |
| llama-3.1-8b | LLM          | out of evidence |  11 |        18.2 |      63.6 |        18.2 |
| llama-3.1-8b | NO_HANDBOOK  | in scope        |  64 |        62.5 |      23.4 |        14.1 |
| llama-3.1-8b | NO_HANDBOOK  | out of evidence |  11 |         0   |      18.2 |        81.8 |
| llama-3.1-8b | NO_VALIDATOR | in scope        |  64 |        70.3 |      17.2 |        10.9 |
| llama-3.1-8b | NO_VALIDATOR | out of evidence |  11 |         0   |      18.2 |        81.8 |
| llama-3.1-8b | PROPOSED     | in scope        |  64 |        59.4 |      23.4 |        15.6 |
| llama-3.1-8b | PROPOSED     | out of evidence |  11 |         0   |       0   |       100   |
| llama-3.1-8b | RAG          | in scope        |  64 |        15.6 |      39.1 |         1.6 |
| llama-3.1-8b | RAG          | out of evidence |  11 |         0   |       9.1 |        36.4 |
| mistral-7b   | DATA         | in scope        |  64 |        71.9 |      25   |         0   |
| mistral-7b   | DATA         | out of evidence |  11 |         9.1 |      72.7 |         0   |
| mistral-7b   | LLM          | in scope        |  64 |        18.8 |      29.7 |         1.6 |
| mistral-7b   | LLM          | out of evidence |  11 |         0   |       9.1 |         0   |
| mistral-7b   | NO_HANDBOOK  | in scope        |  64 |        82.8 |      12.5 |         0   |
| mistral-7b   | NO_HANDBOOK  | out of evidence |  11 |         0   |      63.6 |        18.2 |
| mistral-7b   | NO_VALIDATOR | in scope        |  64 |        75   |      23.4 |         0   |
| mistral-7b   | NO_VALIDATOR | out of evidence |  11 |         0   |      63.6 |        18.2 |
| mistral-7b   | PROPOSED     | in scope        |  64 |        81.2 |      15.6 |         0   |
| mistral-7b   | PROPOSED     | out of evidence |  11 |         0   |      63.6 |         9.1 |
| mistral-7b   | RAG          | in scope        |  64 |        17.2 |      37.5 |         1.6 |
| mistral-7b   | RAG          | out of evidence |  11 |         0   |       0   |         0   |
| qwen2.5-7b   | DATA         | in scope        |  64 |        85.9 |      12.5 |         0   |
| qwen2.5-7b   | DATA         | out of evidence |  11 |         0   |      45.5 |        45.5 |
| qwen2.5-7b   | LLM          | in scope        |  64 |        31.2 |      17.2 |         7.8 |
| qwen2.5-7b   | LLM          | out of evidence |  11 |         0   |       0   |         9.1 |
| qwen2.5-7b   | NO_HANDBOOK  | in scope        |  64 |        81.2 |      12.5 |         4.7 |
| qwen2.5-7b   | NO_HANDBOOK  | out of evidence |  11 |         0   |      18.2 |        81.8 |
| qwen2.5-7b   | NO_VALIDATOR | in scope        |  64 |        82.8 |      14.1 |         1.6 |
| qwen2.5-7b   | NO_VALIDATOR | out of evidence |  11 |         0   |       0   |       100   |
| qwen2.5-7b   | PROPOSED     | in scope        |  64 |        81.2 |      14.1 |         4.7 |
| qwen2.5-7b   | PROPOSED     | out of evidence |  11 |         0   |       0   |       100   |
| qwen2.5-7b   | RAG          | in scope        |  64 |        34.4 |      26.6 |        12.5 |
| qwen2.5-7b   | RAG          | out of evidence |  11 |         0   |       0   |         0   |
