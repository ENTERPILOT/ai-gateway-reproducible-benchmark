# All benchmark metrics over time

All 32 measured metrics across the 10 charted runs on AWS **c7i.large** (excluding superseded runs). Includes all three API dialects (`/v1/chat/completions`, `/v1/responses`, `/v1/messages`) in both streaming and non-streaming modes, plus capacity sweep throughput, CPU usage and efficiency, peak RAM, cold start, and compressed/on-disk image size.

![All metrics over time](charts/history-all.svg)

Raw SVG: [charts/history-all.svg](charts/history-all.svg) · headline summary & run tables: [HISTORY.md](HISTORY.md) · machine-readable: [history.json](history.json)
