# Gateway Benchmark Summary

`instance=c7i.large cpus=2 N=20000 c=10 trials=3`

_Latency = median across 3 trial(s); p99 shows the min–max across trials. rps in the latency table is completed req/s at the fixed concurrency (latency-coupled); see the capacity table for sustained throughput._

## Latency (ms, median of trials)

| target | variant | ok/fail | rps | p50 | p90 | p99 | p99 min–max | ttft p50 | gap p50 | overhead p50 |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| baseline | chat/nonstream | 60000/0 | 25877 | 0.27 | 0.63 | 2.43 | 2.42–2.58 |  |  | 0.00 |
| baseline | chat/stream | 60000/0 | 4392 | 1.95 | 3.86 | 6.99 | 6.61–7.35 | 1.76 | 0.00 | 0.00 |
| baseline | responses/nonstream | 60000/0 | 24342 | 0.31 | 0.69 | 2.20 | 1.91–2.28 |  |  | 0.00 |
| baseline | responses/stream | 60000/0 | 2779 | 3.19 | 5.94 | 9.67 | 9.38–9.97 | 2.82 | 0.00 | 0.00 |
| baseline | messages/nonstream | 60000/0 | 25297 | 0.27 | 0.62 | 2.42 | 2.38–2.82 |  |  | 0.00 |
| baseline | messages/stream | 60000/0 | 3352 | 2.63 | 4.98 | 8.42 | 7.10–8.51 | 2.32 | 0.00 | 0.00 |
| gomodel | chat/nonstream | 60000/0 | 3896 | 2.29 | 4.21 | 6.94 | 6.70–7.14 |  |  | 2.02 |
| gomodel | chat/stream | 60000/0 | 1774 | 5.18 | 8.86 | 12.92 | 12.79–13.01 | 4.23 | 0.00 | 3.23 |
| gomodel | responses/nonstream | 60000/0 | 2711 | 3.25 | 6.23 | 10.14 | 9.90–10.86 |  |  | 2.94 |
| gomodel | responses/stream | 60000/0 | 1098 | 8.52 | 14.19 | 20.38 | 20.24–21.30 | 6.66 | 0.00 | 5.33 |
| gomodel | messages/nonstream | 60000/0 | 4128 | 2.18 | 3.94 | 6.41 | 6.28–6.89 |  |  | 1.91 |
| gomodel | messages/stream | 60000/0 | 1298 | 7.19 | 12.01 | 17.08 | 16.99–18.70 | 5.50 | 0.00 | 4.56 |
| litellm | chat/nonstream | 16430/0 | 98 | 130.79 | 139.49 | 147.13 | 120.20–205.27 |  |  | 130.52 |
| litellm | chat/stream | 8586/0 | 48 | 206.93 | 224.27 | 244.54 | 234.86–265.38 | 126.70 | 0.00 | 204.98 |
| litellm | responses/nonstream | 16320/0 | 91 | 154.26 | 184.98 | 200.89 | 194.84–220.14 |  |  | 153.95 |
| litellm | responses/stream | 8813/0 | 49 | 207.85 | 285.83 | 334.70 | 330.29–340.13 | 63.66 | 2.21 | 204.66 |
| litellm | messages/nonstream | 11976/0 | 61 | 163.27 | 171.92 | 180.33 | 148.95–183.51 |  |  | 163.00 |
| litellm | messages/stream | 8075/0 | 45 | 225.38 | 317.79 | 371.86 | 360.75–375.58 | 65.66 | 2.11 | 222.75 |
| portkey | chat/nonstream | 60000/0 | 944 | 8.86 | 14.00 | 27.22 | 26.63–27.70 |  |  | 8.59 |
| portkey | chat/stream | 60000/0 | 352 | 27.70 | 30.65 | 40.70 | 40.35–42.15 | 27.68 | 0.00 | 25.75 |
| portkey | responses/nonstream | 60000/0 | 986 | 8.92 | 12.72 | 25.97 | 25.36–26.15 |  |  | 8.61 |
| portkey | responses/stream | 60000/0 | 348 | 27.99 | 31.41 | 42.40 | 42.27–42.50 | 27.95 | 0.00 | 24.80 |
| portkey | messages/nonstream | 0/60000 | 0 | — | — | — | — |  |  | — |
| portkey | messages/stream | 0/60000 | 0 | — | — | — | — | — | — | — |
| bifrost | chat/nonstream | 60000/0 | 1885 | 4.47 | 10.27 | 20.01 | 18.17–21.49 |  |  | 4.20 |
| bifrost | chat/stream | 60000/0 | 605 | 15.35 | 25.69 | 37.03 | 34.59–37.95 | 13.40 | 0.00 | 13.40 |
| bifrost | responses/nonstream | 60000/0 | 1758 | 4.80 | 10.97 | 21.28 | 21.27–21.80 |  |  | 4.49 |
| bifrost | responses/stream | 60000/0 | 442 | 21.42 | 34.30 | 49.17 | 48.22–49.67 | 19.99 | 0.00 | 18.23 |
| bifrost | messages/nonstream | 60000/0 | 1716 | 4.83 | 11.41 | 21.77 | 21.76–23.60 |  |  | 4.56 |
| bifrost | messages/stream | 60000/0 | 507 | 18.63 | 30.08 | 43.45 | 43.40–44.03 | 16.90 | 0.00 | 16.00 |
| tensorzero | chat/nonstream | 36004/0 | 200 | 49.99 | 50.15 | 60.07 | 60.06–60.10 |  |  | 49.72 |
| tensorzero | chat/stream | 60000/0 | 456 | 2.90 | 50.03 | 60.00 | 60.00–60.02 | 1.20 | 0.00 | 0.95 |
| tensorzero | responses/nonstream | 0/60000 | 0 | — | — | — | — |  |  | — |
| tensorzero | responses/stream | 0/60000 | 0 | — | — | — | — | — | — | — |
| tensorzero | messages/nonstream | 0/60000 | 0 | — | — | — | — |  |  | — |
| tensorzero | messages/stream | 0/60000 | 0 | — | — | — | — | — | — | — |
| omniroute | chat/nonstream | 14637/0 | 86 | 111.05 | 141.68 | 258.89 | 243.89–283.12 |  |  | 110.78 |
| omniroute | chat/stream | 11239/0 | 66 | 147.43 | 174.47 | 278.64 | 261.46–428.44 | 134.67 | 0.00 | 145.48 |
| omniroute | responses/nonstream | 14573/0 | 86 | 111.05 | 139.33 | 231.74 | 220.81–255.29 |  |  | 110.74 |
| omniroute | responses/stream | 8984/0 | 48 | 204.04 | 238.30 | 386.32 | 349.98–461.13 | 196.60 | 0.00 | 200.85 |
| omniroute | messages/nonstream | 13493/0 | 72 | 133.02 | 168.32 | 280.60 | 279.04–300.02 |  |  | 132.75 |
| omniroute | messages/stream | 9315/0 | 49 | 196.34 | 229.20 | 387.42 | 263.51–389.93 | 188.93 | 0.00 | 193.71 |
| llmgateway | chat/nonstream | 60000/0 | 617 | 13.22 | 22.55 | 49.23 | 46.17–50.24 |  |  | 12.95 |
| llmgateway | chat/stream | 49584/0 | 282 | 32.79 | 46.49 | 106.38 | 100.11–120.49 | 29.47 | 0.00 | 30.84 |
| llmgateway | responses/nonstream | 60000/0 | 553 | 13.95 | 24.31 | 71.67 | 67.86–78.47 |  |  | 13.64 |
| llmgateway | responses/stream | 39321/0 | 227 | 40.76 | 52.51 | 120.29 | 108.98–120.68 | 35.58 | 0.00 | 37.57 |
| llmgateway | messages/nonstream | 60000/0 | 568 | 14.22 | 24.22 | 39.51 | 35.39–42.25 |  |  | 13.95 |
| llmgateway | messages/stream | 60000/0 | 395 | 21.87 | 31.72 | 51.30 | 44.91–57.55 | 16.77 | 0.00 | 19.24 |

## Capacity (chat non-stream, sustained req/s by concurrency)

| target | c=1 | c=2 | c=4 | c=8 | c=16 | c=32 | c=64 | c=128 | c=256 | peak rps | @c | knee c |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| baseline | 13675 | 21000 | 27290 | 29063 | 29335 | 29767 | 28914 | 27911 | 27494 | 29767 | 32 | 8 |
| gomodel | 2018 | 3001 | 3425 | 3852 | 4018 | 4292 | 4234 | 3967 | 3868 | 4292 | 32 | 32 |
| litellm | 92 | 123 | 123 | 121 | 123 | 120 | 119 | 112 | 102 | 123 | 4 | 2 |
| portkey | 729 | 990 | 1008 | 1019 | 1030 | 986 | 949 | 928 | 900 | 1030 | 16 | 2 |
| bifrost | 1186 | 1751 | 1816 | 1877 | 1936 | 1858 | 1851 | 1808 | 1780 | 1936 | 16 | 8 |
| tensorzero | 20 | 40 | 80 | 161 | 321 | 638 | 1270 | 2529 | 4878 | 4878 | 256 | 256 |
| omniroute | 47 | 60 | 66 | 67 | 70 | 72 | 69 | 66 | 65 | 72 | 32 | 16 |
| llmgateway | 131 | 241 | 389 | 548 | 647 | 943 | 1014 | 1040 | 835 | 1040 | 128 | 64 |

## Resources

| gateway | image MB (compressed) | image MB (on-disk) | startup s | idle MB | peak MB | avg CPU % | load rps | rps/CPU% |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| gomodel | 19.9 | 54.4 | 1.08 | 79.8 | 55.8 | 107.7 | 3857 | 35.8 |
| litellm | 785.7 | 2572.1 | 32.69 | 2048.0 | 2047.0 | 194.0 | 118 | 0.6 |
| portkey | 57.9 | 177.4 | 1.84 | 131.7 | 118.5 | 114.5 | 1013 | 8.8 |
| bifrost | 123.2 | 352.9 | 12.69 | 431.2 | 433.1 | 134.6 | 1875 | 13.9 |
| tensorzero | 88.0 | 246.9 | 1.11 | 108.7 | 92.3 | 6.0 | 199 | 33.2 |
| omniroute | 496.6 | 1665.9 | 10.85 | 941.9 | 948.6 | 106.3 | 65 | 0.6 |
| llmgateway | 813.3 | 2948.4 | 18.10 | 825.2 | 836.1 | 121.5 | 605 | 5.0 |
