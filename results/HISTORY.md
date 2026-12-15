# Run history

Newest first. Latency is chat/completions non-streaming, median across trials. Peak req/s comes from the capacity sweep, RAM from `docker stats` under sustained load. Raw data for each run is in the directory named after it; `history.json` holds the same numbers in machine-readable form.

![History chart](charts/history.svg)

Looking for every dialect and metric over time? See [all 32 metrics over time](ALL_METRICS.md) ([SVG](charts/history-all.svg)).

## 2026-12-14 — 20261214-221413

`20261214-221413` · 2026-12-14 · AWS **c7i.large** (2 vCPU) · N=20,000 per variant · c=10 · 3 trial(s) · LiteLLM workers=2

| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |
|---|---|---|--:|--:|--:|--:|--:|--:|:-:|
| GoModel | 0.2.13 | `enterpilot/gomodel:latest` | 2.29 | 6.94 | 4,292 | 79.8 | 1.08 | 19.9 | 6/6 |
| Bifrost | 2.9.1 | `maximhq/bifrost:latest` | 4.47 | 20.01 | 1,936 | 433.1 | 12.69 | 123.2 | 6/6 |
| Portkey † | 1.15.2 | `portkeyai/gateway:latest` | 8.86 | 27.22 | 1,030 | 131.7 | 1.84 | 57.9 | 4/6 |
| LiteLLM | 1.113.4 | `litellm/litellm:main-stable` | 130.79 | 147.13 | 123 | 2,048 | 32.69 | 785.7 | 6/6 |
| TensorZero † | 2026.6.0 | `tensorzero/gateway:latest` | 49.99 | 60.07 | 4,878 | 108.7 | 1.11 | 88.0 | 2/6 |
| OmniRoute | 3.8.55 | `diegosouzapw/omniroute:latest` | 111.05 | 258.89 | 72 | 948.6 | 10.85 | 496.6 | 6/6 |
| LLMGateway | main | `ghcr.io/theopenco/llmgateway-gateway:latest` | 13.22 | 49.23 | 1,040 | 836.1 | 18.10 | 813.3 | 6/6 |

† not re-measured in this run — values carried over from an earlier run on the same hardware and load: Portkey (from `20261111-140559`), TensorZero (from `20261111-140559`).

Full tables: [`20261214-221413/summary.md`](20261214-221413/summary.md)

## 2026-12-01 — 20261201-104656

`20261201-104656` · 2026-12-01 · AWS **c7i.large** (2 vCPU) · N=20,000 per variant · c=10 · 3 trial(s) · LiteLLM workers=2

| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |
|---|---|---|--:|--:|--:|--:|--:|--:|:-:|
| GoModel | 0.2.7 | `enterpilot/gomodel:latest` | 2.32 | 6.87 | 4,350 | 82.5 | 1.06 | 19.3 | 6/6 |
| Bifrost | 2.7.0 | `maximhq/bifrost:latest` | 4.73 | 20.68 | 1,844 | 386.7 | 16.25 | 121.6 | 6/6 |
| Portkey † | 1.15.2 | `portkeyai/gateway:latest` | 8.86 | 27.22 | 1,030 | 131.7 | 1.84 | 57.9 | 4/6 |
| LiteLLM | 1.111.1 | `litellm/litellm:main-stable` | 79.16 | 110.38 | 134 | 2,322 | 49.45 | 662.6 | 6/6 |
| TensorZero † | 2026.6.0 | `tensorzero/gateway:latest` | 49.99 | 60.07 | 4,878 | 108.7 | 1.11 | 88.0 | 2/6 |
| OmniRoute | 3.8.54 | `diegosouzapw/omniroute:latest` | 128.36 | 271.94 | 77 | 893.5 | 10.50 | 504.4 | 6/6 |
| LLMGateway | main | `ghcr.io/theopenco/llmgateway-gateway:latest` | 15.61 | 61.23 | 1,135 | 858.0 | 19.36 | 745.8 | 6/6 |

† not re-measured in this run — values carried over from an earlier run on the same hardware and load: Portkey (from `20261111-140559`), TensorZero (from `20261111-140559`).

Full tables: [`20261201-104656/summary.md`](20261201-104656/summary.md)

## 2026-11-11 — 20261111-140559

`20261111-140559` · 2026-11-11 · AWS **c7i.large** (2 vCPU) · N=20,000 per variant · c=10 · 3 trial(s) · LiteLLM workers=2

| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |
|---|---|---|--:|--:|--:|--:|--:|--:|:-:|
| GoModel | 0.2.3 | `enterpilot/gomodel:latest` | 1.98 | 5.81 | 5,171 | 76.3 | 0.94 | 22.7 | 6/6 |
| Bifrost | 2.5.1 | `maximhq/bifrost:latest` | 4.08 | 19.42 | 2,136 | 374.0 | 13.50 | 99.0 | 6/6 |
| Portkey | 1.15.2 | `portkeyai/gateway:latest` | 8.86 | 27.22 | 1,030 | 131.7 | 1.84 | 57.9 | 4/6 |
| LiteLLM | 1.109.0 | `litellm/litellm:main-stable` | 51.95 | 68.47 | 192 | 1,785 | 29.60 | 395.6 | 6/6 |
| TensorZero | 2026.6.0 | `tensorzero/gateway:latest` | 49.99 | 60.07 | 4,878 | 108.7 | 1.11 | 88.0 | 2/6 |
| OmniRoute | 3.8.53 | `diegosouzapw/omniroute:latest` | 107.55 | 236.85 | 92 | 793.0 | 7.99 | 496.3 | 6/6 |
| LLMGateway | main | `ghcr.io/theopenco/llmgateway-gateway:latest` | 13.31 | 50.94 | 1,247 | 844.3 | 12.71 | 740.8 | 6/6 |

Full tables: [`20261111-140559/summary.md`](20261111-140559/summary.md)

## 2026-11-02 — 20261102-121236

`20261102-121236` · 2026-11-02 · AWS **c7i.large** (2 vCPU) · N=20,000 per variant · c=10 · 5 trial(s) · LiteLLM workers=2

| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |
|---|---|---|--:|--:|--:|--:|--:|--:|:-:|
| GoModel | 0.2.1 | `enterpilot/gomodel:latest` | 2.12 | 6.45 | 4,901 | 72.6 | 0.60 | 22.1 | 6/6 |
| Bifrost | 2.4.0 | `maximhq/bifrost:latest` | 4.33 | 19.07 | 2,005 | 380.3 | 9.03 | 97.7 | 6/6 |
| Portkey | 1.15.2 | `portkeyai/gateway:latest` | 9.36 | 29.50 | 967 | 129.2 | 2.35 | 57.9 | 4/6 |
| LiteLLM | 1.106.6 | `litellm/litellm:main-stable` | 60.16 | 74.10 | 203 | 1,632 | 32.74 | 391.8 | 6/6 |
| TensorZero | 2026.6.0 | `tensorzero/gateway:latest` | 49.98 | 60.09 | 4,667 | 115.0 | 0.60 | 88.0 | 2/6 |
| OmniRoute | 3.8.52 | `diegosouzapw/omniroute:latest` | 107.04 | 231.31 | 92 | 711.4 | 5.35 | 415.9 | 6/6 |
| LLMGateway | 1.24.0 | `ghcr.io/theopenco/llmgateway-gateway:latest` | 16.55 | 46.69 | 1,248 | 754.5 | 15.34 | 745.8 | 6/6 |

Full tables: [`20261102-121236/summary.md`](20261102-121236/summary.md)

## 2026-09-28 — 20260928-043817

`20260928-043817` · 2026-09-28 · AWS **c7i.large** (2 vCPU) · N=20,000 per variant · c=10 · 5 trial(s) · LiteLLM workers=2

| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |
|---|---|---|--:|--:|--:|--:|--:|--:|:-:|
| GoModel | 0.1.98 | `enterpilot/gomodel:latest` | 2.22 | 6.88 | 4,498 | 73.6 | 0.81 | 20.6 | 6/6 |
| Bifrost | 2.2.3 | `maximhq/bifrost:latest` | 4.18 | 18.92 | 2,079 | 289.9 | 6.50 | 84.8 | 6/6 |
| Portkey | 1.15.2 | `portkeyai/gateway:latest` | 9.63 | 29.11 | 934 | 126.7 | 2.30 | 57.9 | 4/6 |
| LiteLLM | 1.103.0 | `litellm/litellm:main-stable` | 55.76 | 66.60 | 220 | 1,488 | 26.77 | 365.0 | 6/6 |
| TensorZero | 2026.6.0 | `tensorzero/gateway:latest` | 49.98 | 60.05 | 4,784 | 106.7 | 0.60 | 88.0 | 2/6 |
| OmniRoute | 3.8.50 | `diegosouzapw/omniroute:latest` | 145.23 | 391.68 | 67 | 954.4 | 6.24 | 1,182 | 6/6 |

Full tables: [`20260928-043817/summary.md`](20260928-043817/summary.md)

## 2026-09-18 — 20260918-212130

`20260918-212130` · 2026-09-18 · AWS **c7i.large** (2 vCPU) · N=20,000 per variant · c=10 · 5 trial(s) · LiteLLM workers=2

| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |
|---|---|---|--:|--:|--:|--:|--:|--:|:-:|
| GoModel | 0.1.94 | `enterpilot/gomodel:latest` | 2.34 | 7.19 | 4,215 | 91.8 | 1.03 | 20.6 | 6/6 |
| Bifrost | 2.2.1 | `maximhq/bifrost:latest` | 4.30 | 20.50 | 1,984 | 298.9 | 7.80 | 84.6 | 6/6 |
| Portkey † | 1.15.2 | `portkeyai/gateway:latest` | 9.87 | 32.14 | 907 | 123.9 | 2.17 | 57.9 | 4/6 |
| LiteLLM | 1.101.0 | `litellm/litellm:main-stable` | 44.05 | 67.30 | 242 | 1,352 | 22.08 | 357.9 | 6/6 |
| TensorZero † | 2026.6.0 | `tensorzero/gateway:latest` | 49.97 | 60.15 | 4,498 | 105.2 | 0.58 | 88.0 | 2/6 |
| OmniRoute | 3.8.50 | `diegosouzapw/omniroute:latest` | 170.84 | 399.48 | 56 | 1,098 | 10.76 | 1,182 | 6/6 |

† not re-measured in this run — values carried over from an earlier run on the same hardware and load: Portkey (from `20260829-183422`), TensorZero (from `20260829-183422`).

Full tables: [`20260918-212130/summary.md`](20260918-212130/summary.md)

## 2026-08-29 — 20260829-183422

`20260829-183422` · 2026-08-29 · AWS **c7i.large** (2 vCPU) · N=20,000 per variant · c=10 · 5 trial(s) · LiteLLM workers=2

| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |
|---|---|---|--:|--:|--:|--:|--:|--:|:-:|
| GoModel | 0.1.83 | `enterpilot/gomodel:latest` | 2.35 | 8.80 | 3,610 | 42.7 | 0.58 | 14.4 | 6/6 |
| Bifrost | 2.0.0 | `maximhq/bifrost:latest` | 3.82 | 27.80 | 1,992 | 275.8 | 8.67 | 81.6 | 5/6 |
| Portkey | 1.15.2 | `portkeyai/gateway:latest` | 9.87 | 32.14 | 907 | 123.9 | 2.17 | 57.9 | 4/6 |
| LiteLLM | 1.98.0 | `litellm/litellm:main-stable` | 42.44 | 61.93 | 250 | 2,173 | 31.25 | 353.9 | 6/6 |
| TensorZero | 2026.6.0 | `tensorzero/gateway:latest` | 49.97 | 60.15 | 4,498 | 105.2 | 0.58 | 88.0 | 2/6 |
| OmniRoute | 3.8.50 | `diegosouzapw/omniroute:latest` | 186.63 | 456.23 | 53 | 936.1 | 6.41 | 1,182 | 6/6 |

Full tables: [`20260829-183422/summary.md`](20260829-183422/summary.md)

## 2026-08-20 — 20260820-183544

`20260820-183544` · 2026-08-20 · AWS **c7i.large** (2 vCPU) · N=20,000 per variant · c=10 · 5 trial(s) · LiteLLM workers=2

| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |
|---|---|---|--:|--:|--:|--:|--:|--:|:-:|
| GoModel | 0.1.79 | `enterpilot/gomodel:latest` | 2.06 | 7.79 | 4,212 | 98.4 | 0.76 | 14.1 | 6/6 |
| Bifrost | 1.6.11 | `maximhq/bifrost:latest` | 3.04 | 19.23 | 2,624 | 220.7 | 6.71 | 80.3 | 5/6 |
| Portkey | 1.15.2 | `portkeyai/gateway:latest` | 9.14 | 29.37 | 982 | 120.1 | 0.99 | 57.9 | 4/6 |
| LiteLLM | 1.97.0 | `litellm/litellm:main-stable` | 35.85 | 53.32 | 276 | 2,092 | 26.50 | 353.9 | 6/6 |

Full tables: [`20260820-183544/summary.md`](20260820-183544/summary.md)

## 2026-07-21 — 20260721-121034

`20260721-121034` · 2026-07-21 · AWS **c7i.large** (2 vCPU) · N=20,000 per variant · c=10 · 5 trial(s) · LiteLLM workers=2

| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |
|---|---|---|--:|--:|--:|--:|--:|--:|:-:|
| GoModel | — | `gomodel-bench:local` | 2.19 | 8.30 | 4,154 | 76.7 | 0.62 | 16.8 | 6/6 |
| Bifrost | — | `maximhq/bifrost:latest` | 3.09 | 20.85 | 2,534 | 216.3 | 5.25 | 79.0 | 5/6 |
| Portkey | — | `portkeyai/gateway:latest` | 10.13 | 32.02 | 883 | 119.7 | 1.09 | 57.9 | 4/6 |
| LiteLLM | — | `ghcr.io/berriai/litellm:main-stable` | 38.78 | 54.18 | 265 | 2,264 | 28.93 | 334.2 | 6/6 |

Full tables: [`20260721-121034/summary.md`](20260721-121034/summary.md)

## 2026-06-25 — 20260625-182538

`20260625-182538` · 2026-06-25 · AWS **c7i.large** (2 vCPU) · N=8,000 per variant · c=10 · 2 trial(s) · LiteLLM workers=2

| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |
|---|---|---|--:|--:|--:|--:|--:|--:|:-:|
| GoModel | — | `gomodel-bench:local` | 1.81 | 6.88 | 4,928 | 54.7 | 0.56 | — | 6/6 |
| Bifrost | — | `maximhq/bifrost:latest` | 2.51 | 18.27 | 3,088 | 164.1 | 7.07 | — | 5/6 |
| Portkey | — | `portkeyai/gateway:latest` | 9.70 | 30.54 | 946 | 124.4 | 1.05 | — | 4/6 |
| LiteLLM | — | `ghcr.io/berriai/litellm:main-stable` | 30.56 | 39.26 | 324 | 2,273 | 25.49 | — | 6/6 |

Full tables: [`20260625-182538/summary.md`](20260625-182538/summary.md)

## 2026-06-25 — 20260625-160856

`20260625-160856` · 2026-06-25 · AWS **c7i.large** (2 vCPU) · N=8,000 per variant · c=10 · 2 trial(s) · LiteLLM workers=1

> **Superseded by `20260625-182538`, not charted.** LiteLLM ran with a single worker here. The run was repeated the same day with identical images, LiteLLM at one worker per vCPU (num_workers=2) and a 200-request warmup; that rerun is the published reference.

| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |
|---|---|---|--:|--:|--:|--:|--:|--:|:-:|
| GoModel | — | `gomodel-bench:local` | 2.16 | 8.29 | 4,202 | 51.3 | 0.66 | — | 6/6 |
| Bifrost | — | `maximhq/bifrost:latest` | 2.91 | 21.01 | 2,664 | 159.0 | 6.74 | — | 5/6 |
| Portkey | — | `portkeyai/gateway:latest` | 11.39 | 35.47 | 758 | 114.2 | 1.07 | — | 4/6 |
| LiteLLM | — | `ghcr.io/berriai/litellm:main-stable` | 44.45 | 61.71 | 223 | 1,009 | 14.82 | — | 6/6 |

Full tables: [`20260625-160856/summary.md`](20260625-160856/summary.md)

## 2026-06-20 — 20260620-202320

`20260620-202320` · 2026-06-20 · AWS **t2.micro** (1 vCPU) · N=300 per variant · c=10 · 1 trial(s) · LiteLLM workers=1

| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |
|---|---|---|--:|--:|--:|--:|--:|--:|:-:|
| GoModel | — | `gomodel-bench:local` | 9.20 | 19.10 | — | 32.4 | — | — | 6/6 |
| Bifrost | — | `maximhq/bifrost:latest` | 1.12 | 223.05 | — | 266.6 | — | — | 6/6 |
| Portkey | — | `portkeyai/gateway:latest` | 38.71 | 72.77 | — | 64.9 | — | — | 4/6 |
| LiteLLM | — | `ghcr.io/berriai/litellm:main-stable` | 71.96 | 96.96 | — | 559.3 | — | — | 6/6 |

Full tables: [`20260620-202320/summary.md`](20260620-202320/summary.md)
