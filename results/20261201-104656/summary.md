# Gateway Benchmark Summary

`instance=c7i.large cpus=2 N=20000 c=10 trials=3`

_Latency = median across 3 trial(s); p99 shows the min–max across trials. rps in the latency table is completed req/s at the fixed concurrency (latency-coupled); see the capacity table for sustained throughput._

## Latency (ms, median of trials)

| target | variant | ok/fail | rps | p50 | p90 | p99 | p99 min–max | ttft p50 | gap p50 | overhead p50 |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| baseline | chat/nonstream | 60000/0 | 25361 | 0.27 | 0.60 | 3.16 | 2.88–3.77 |  |  | 0.00 |
| baseline | chat/stream | 60000/0 | 4201 | 2.07 | 4.05 | 7.19 | 6.97–7.25 | 1.85 | 0.00 | 0.00 |
| baseline | responses/nonstream | 60000/0 | 23266 | 0.32 | 0.75 | 2.19 | 2.18–2.41 |  |  | 0.00 |
| baseline | responses/stream | 60000/0 | 2600 | 3.38 | 6.35 | 10.57 | 9.54–10.74 | 2.97 | 0.00 | 0.00 |
| baseline | messages/nonstream | 60000/0 | 23916 | 0.28 | 0.68 | 2.87 | 2.73–3.07 |  |  | 0.00 |
| baseline | messages/stream | 60000/0 | 3224 | 2.74 | 5.16 | 8.31 | 8.16–9.43 | 2.43 | 0.00 | 0.00 |
| gomodel | chat/nonstream | 60000/0 | 3863 | 2.32 | 4.20 | 6.87 | 6.81–6.95 |  |  | 2.05 |
| gomodel | chat/stream | 60000/0 | 1749 | 5.25 | 8.87 | 13.13 | 13.02–13.27 | 4.27 | 0.00 | 3.18 |
| gomodel | responses/nonstream | 60000/0 | 2719 | 3.25 | 6.14 | 10.47 | 10.39–10.55 |  |  | 2.93 |
| gomodel | responses/stream | 60000/0 | 1039 | 8.95 | 14.92 | 21.91 | 21.28–22.20 | 7.06 | 0.00 | 5.57 |
| gomodel | messages/nonstream | 60000/0 | 3874 | 2.31 | 4.20 | 6.94 | 6.77–6.96 |  |  | 2.03 |
| gomodel | messages/stream | 60000/0 | 1140 | 8.16 | 13.72 | 19.71 | 19.27–19.86 | 6.16 | 0.00 | 5.42 |
| litellm | chat/nonstream | 23462/0 | 130 | 79.16 | 96.96 | 110.38 | 98.10–156.64 |  |  | 78.89 |
| litellm | chat/stream | 7823/0 | 46 | 212.62 | 283.21 | 307.41 | 256.21–347.42 | 130.36 | 0.00 | 210.55 |
| litellm | responses/nonstream | 18102/0 | 92 | 106.81 | 116.02 | 125.90 | 120.89–145.37 |  |  | 106.49 |
| litellm | responses/stream | 11737/0 | 65 | 154.25 | 208.13 | 247.96 | 241.41–253.69 | 149.54 | 0.00 | 150.87 |
| litellm | messages/nonstream | 16814/0 | 99 | 100.11 | 109.79 | 124.59 | 118.43–148.17 |  |  | 99.83 |
| litellm | messages/stream | 9521/0 | 53 | 194.26 | 268.48 | 315.07 | 302.48–316.13 | 55.30 | 1.85 | 191.52 |
| portkey | chat/nonstream | 60000/0 | 944 | 8.86 | 14.00 | 27.22 | 26.63–27.70 |  |  | 8.59 |
| portkey | chat/stream | 60000/0 | 352 | 27.70 | 30.65 | 40.70 | 40.35–42.15 | 27.68 | 0.00 | 25.63 |
| portkey | responses/nonstream | 60000/0 | 986 | 8.92 | 12.72 | 25.97 | 25.36–26.15 |  |  | 8.60 |
| portkey | responses/stream | 60000/0 | 348 | 27.99 | 31.41 | 42.40 | 42.27–42.50 | 27.95 | 0.00 | 24.61 |
| portkey | messages/nonstream | 0/60000 | 0 | — | — | — | — |  |  | — |
| portkey | messages/stream | 0/60000 | 0 | — | — | — | — | — | — | — |
| bifrost | chat/nonstream | 60000/0 | 1786 | 4.73 | 10.75 | 20.68 | 20.14–20.98 |  |  | 4.46 |
| bifrost | chat/stream | 60000/0 | 574 | 16.19 | 27.00 | 38.85 | 38.43–40.38 | 14.13 | 0.00 | 14.12 |
| bifrost | responses/nonstream | 60000/0 | 1692 | 4.99 | 11.20 | 22.06 | 21.84–22.27 |  |  | 4.67 |
| bifrost | responses/stream | 60000/0 | 424 | 22.16 | 35.79 | 50.74 | 50.61–51.74 | 20.65 | 0.00 | 18.78 |
| bifrost | messages/nonstream | 60000/0 | 1644 | 5.14 | 11.62 | 22.90 | 22.49–23.49 |  |  | 4.86 |
| bifrost | messages/stream | 60000/0 | 483 | 19.54 | 31.46 | 46.05 | 45.15–46.11 | 17.65 | 0.00 | 16.80 |
| tensorzero | chat/nonstream | 36004/0 | 200 | 49.99 | 50.15 | 60.07 | 60.06–60.10 |  |  | 49.72 |
| tensorzero | chat/stream | 60000/0 | 456 | 2.90 | 50.03 | 60.00 | 60.00–60.02 | 1.20 | 0.00 | 0.83 |
| tensorzero | responses/nonstream | 0/60000 | 0 | — | — | — | — |  |  | — |
| tensorzero | responses/stream | 0/60000 | 0 | — | — | — | — | — | — | — |
| tensorzero | messages/nonstream | 0/60000 | 0 | — | — | — | — |  |  | — |
| tensorzero | messages/stream | 0/60000 | 0 | — | — | — | — | — | — | — |
| omniroute | chat/nonstream | 13310/0 | 74 | 128.36 | 169.84 | 271.94 | 263.20–287.34 |  |  | 128.09 |
| omniroute | chat/stream | 9609/0 | 54 | 181.28 | 217.86 | 376.27 | 360.19–382.85 | 167.95 | 0.00 | 179.21 |
| omniroute | responses/nonstream | 13336/0 | 75 | 127.70 | 166.21 | 267.12 | 249.97–281.44 |  |  | 127.38 |
| omniroute | responses/stream | 8847/0 | 49 | 196.97 | 223.52 | 394.60 | 391.02–401.97 | 190.05 | 0.00 | 193.59 |
| omniroute | messages/nonstream | 13459/0 | 74 | 128.33 | 167.17 | 261.30 | 240.89–263.55 |  |  | 128.05 |
| omniroute | messages/stream | 9383/0 | 52 | 187.99 | 212.52 | 377.07 | 346.17–380.02 | 179.79 | 0.00 | 185.25 |
| llmgateway | chat/nonstream | 60000/0 | 532 | 15.61 | 26.90 | 61.23 | 59.19–62.31 |  |  | 15.34 |
| llmgateway | chat/stream | 49326/0 | 274 | 31.81 | 48.24 | 109.71 | 91.41–126.99 | 27.37 | 0.00 | 29.74 |
| llmgateway | responses/nonstream | 60000/0 | 463 | 16.52 | 29.32 | 60.20 | 55.77–82.36 |  |  | 16.20 |
| llmgateway | responses/stream | 40949/0 | 228 | 38.62 | 52.89 | 104.13 | 102.98–108.25 | 32.25 | 0.00 | 35.24 |
| llmgateway | messages/nonstream | 60000/0 | 490 | 15.45 | 27.69 | 46.49 | 46.10–50.31 |  |  | 15.17 |
| llmgateway | messages/stream | 59013/0 | 329 | 25.02 | 37.33 | 57.56 | 56.83–61.55 | 19.76 | 0.00 | 22.28 |

## Capacity (chat non-stream, sustained req/s by concurrency)

| target | c=1 | c=2 | c=4 | c=8 | c=16 | c=32 | c=64 | c=128 | c=256 | peak rps | @c | knee c |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| baseline | 13504 | 19057 | 26251 | 27567 | 27676 | 28395 | 26306 | 26348 | 25574 | 28395 | 32 | 8 |
| gomodel | 2030 | 3043 | 3509 | 3948 | 4154 | 4350 | 4185 | 4302 | 4028 | 4350 | 32 | 16 |
| litellm | 102 | 105 | 134 | 104 | 129 | 133 | 128 | 122 | 115 | 134 | 4 | 4 |
| portkey | 729 | 990 | 1008 | 1019 | 1030 | 986 | 949 | 928 | 900 | 1030 | 16 | 2 |
| bifrost | 1203 | 1718 | 1795 | 1839 | 1823 | 1844 | 1738 | 1741 | 1743 | 1844 | 32 | 4 |
| tensorzero | 20 | 40 | 80 | 161 | 321 | 638 | 1270 | 2529 | 4878 | 4878 | 256 | 256 |
| omniroute | 55 | 69 | 73 | 76 | 74 | 77 | 73 | 68 | 63 | 77 | 32 | 8 |
| llmgateway | 107 | 201 | 328 | 537 | 722 | 980 | 1104 | 1135 | 931 | 1135 | 128 | 64 |

## Resources

| gateway | image MB (compressed) | image MB (on-disk) | startup s | idle MB | peak MB | avg CPU % | load rps | rps/CPU% |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| gomodel | 19.3 | 52.4 | 1.06 | 82.5 | 57.5 | 106.6 | 3955 | 37.1 |
| litellm | 662.6 | 2180.5 | 49.45 | 2322.4 | 2322.4 | 191.0 | 127 | 0.7 |
| portkey | 57.9 | 177.4 | 1.84 | 131.7 | 118.5 | 114.5 | 1013 | 8.8 |
| bifrost | 121.6 | 348.9 | 16.25 | 386.7 | 371.4 | 134.7 | 1796 | 13.3 |
| tensorzero | 88.0 | 246.9 | 1.11 | 108.7 | 92.3 | 6.0 | 199 | 33.2 |
| omniroute | 504.4 | 1689.3 | 10.50 | 889.2 | 893.5 | 102.4 | 70 | 0.7 |
| llmgateway | 745.8 | 2733.7 | 19.36 | 848.2 | 858.0 | 126.0 | 495 | 3.9 |
