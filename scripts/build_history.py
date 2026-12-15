#!/usr/bin/env python3
"""Aggregate every recorded run into a history + charts + README tables.

Reads  results/<stamp>/summary.json (one per run, see record_run.py)
Writes results/history.json          one compact record per run
       results/charts/history.svg    headline metrics over time, per gateway
       results/HISTORY.md            per-run tables, newest first
       README.md                     the block between the history markers

Runs on a different instance type than the chart's reference type still land
in history.json and HISTORY.md; the chart only plots like-for-like hardware.
A run whose meta.json names a `superseded_by` rerun is kept in history.json and
HISTORY.md (marked as superseded) but left off the chart.
Stdlib only.
"""
import argparse
import glob
import json
import math
import os
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RESULTS = os.path.join(ROOT, "results")
README = os.path.join(ROOT, "README.md")
MARK_START, MARK_END = "<!-- history:start -->", "<!-- history:end -->"
# Shown under the chart in README.md; a fixed fact about where the history comes from.
MOVE_NOTE = ("> Moved here from the [GoModel repository](https://github.com/ENTERPILOT/GoModel)\n"
             "> (`docs/2026-06-25_aws_gateway_benchmark`) on 20 August 2026. The runs from June and\n"
             "> July 2026 were made with that original harness and are part of the history.")

GATEWAYS = ["gomodel", "bifrost", "portkey", "litellm", "tensorzero", "omniroute", "llmgateway"]
LABEL = {"gomodel": "GoModel", "bifrost": "Bifrost", "portkey": "Portkey", "litellm": "LiteLLM",
         "tensorzero": "TensorZero", "omniroute": "OmniRoute", "llmgateway": "LLMGateway"}
# Fixed categorical hue per gateway (never cycled), validated for CVD separation.
COLOR = {"gomodel": "#2a78d6", "bifrost": "#eb6834", "portkey": "#1baf7a", "litellm": "#eda100",
         "tensorzero": "#4a3aa7", "omniroute": "#e87ba4", "llmgateway": "#e34948"}
EXTRA_COLORS = ["#008300", "#7a5c00", "#00838f"]


def label(gw):
    return LABEL.get(gw, gw.capitalize())


def color(gw):
    """Known gateways keep their hue; a new gateways/<name>/ gets the next free one."""
    if gw not in COLOR:
        n = len(COLOR) - len(LABEL)
        COLOR[gw] = EXTRA_COLORS[n] if n < len(EXTRA_COLORS) else "#52514e"
    return COLOR[gw]


def ordered(names):
    """Known gateways first, in their usual order, then anything new alphabetically."""
    names = set(names)
    return [g for g in GATEWAYS if g in names] + sorted(g for g in names if g not in GATEWAYS)

# (key, panel title, unit, lower-is-better)
METRICS = [
    ("chat_p50_ms", "Latency p50 · chat, non-stream", "ms", True),
    ("chat_p99_ms", "Latency p99 · chat, non-stream", "ms", True),
    ("chat_stream_ttft_p50_ms", "Time to first token p50 · chat, stream", "ms", True),
    ("chat_stream_p99_ms", "Latency p99 · chat, stream", "ms", True),
    ("peak_rps", "Peak throughput", "req/s", False),
    ("peak_mem_mb", "Peak RAM under load", "MB", True),
    ("startup_s", "Cold start to first 200", "s", True),
    ("image_mb", "Image size, compressed", "MB", True),
]

# Full metric breakdown for results/charts/history-all.svg: (section title, 4 panels per row).
ALL_METRIC_GROUPS = [
    ("Chat Completions · non-stream (/v1/chat/completions)", [
        ("chat_p50_ms", "Latency p50", "ms", True),
        ("chat_p90_ms", "Latency p90", "ms", True),
        ("chat_p99_ms", "Latency p99", "ms", True),
        ("chat_rps", "Throughput @ c=10", "req/s", False),
    ]),
    ("Chat Completions · stream (/v1/chat/completions)", [
        ("chat_stream_ttft_p50_ms", "Time to first token p50", "ms", True),
        ("chat_stream_p50_ms", "Total latency p50", "ms", True),
        ("chat_stream_p99_ms", "Total latency p99", "ms", True),
        ("chat_stream_rps", "Throughput @ c=10", "req/s", False),
    ]),
    ("OpenAI Responses · non-stream (/v1/responses · spec-shaped mock from Nov 2026)", [
        ("responses_p50_ms", "Latency p50", "ms", True),
        ("responses_p90_ms", "Latency p90", "ms", True),
        ("responses_p99_ms", "Latency p99", "ms", True),
        ("responses_rps", "Throughput @ c=10", "req/s", False),
    ]),
    ("OpenAI Responses · stream (/v1/responses · spec-shaped mock from Nov 2026)", [
        ("responses_stream_ttft_p50_ms", "Time to first token p50", "ms", True),
        ("responses_stream_p50_ms", "Total latency p50", "ms", True),
        ("responses_stream_p99_ms", "Total latency p99", "ms", True),
        ("responses_stream_rps", "Throughput @ c=10", "req/s", False),
    ]),
    ("Anthropic Messages · non-stream (/v1/messages)", [
        ("messages_p50_ms", "Latency p50", "ms", True),
        ("messages_p90_ms", "Latency p90", "ms", True),
        ("messages_p99_ms", "Latency p99", "ms", True),
        ("messages_rps", "Throughput @ c=10", "req/s", False),
    ]),
    ("Anthropic Messages · stream (/v1/messages)", [
        ("messages_stream_ttft_p50_ms", "Time to first token p50", "ms", True),
        ("messages_stream_p50_ms", "Total latency p50", "ms", True),
        ("messages_stream_p99_ms", "Total latency p99", "ms", True),
        ("messages_stream_rps", "Throughput @ c=10", "req/s", False),
    ]),
    ("Capacity & CPU efficiency", [
        ("peak_rps", "Peak throughput (sweep)", "req/s", False),
        ("load_rps", "Sustained throughput @ c=10", "req/s", False),
        ("avg_cpu_pct", "Average CPU under load", "%", True),
        ("rps_per_cpu_pct", "CPU efficiency", "req/s per CPU%", False),
    ]),
    ("Memory, cold start & image footprint", [
        ("peak_mem_mb", "Peak RAM under load", "MB", True),
        ("startup_s", "Cold start to first 200", "s", True),
        ("image_mb", "Image size, compressed", "MB", True),
        ("image_disk_mb", "Image size, on disk", "MB", True),
    ]),
]


def load(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def dig(d, *keys):
    for k in keys:
        if not isinstance(d, dict):
            return None
        d = d.get(k)
    return d if isinstance(d, (int, float)) else None


def run_date(stamp, meta):
    if meta.get("date"):
        return meta["date"]
    # legacy runs: stamp is YYYYMMDD-HHMMSS (UTC)
    return datetime.strptime(stamp, "%Y%m%d-%H%M%S").strftime("%Y-%m-%dT%H:%M:%SZ")


def record(stamp, summary):
    meta = summary.get("meta") or {}
    rec = {
        "run": stamp,
        "date": run_date(stamp, meta),
        "instance_type": meta.get("instance_type"),
        "cpus": meta.get("cpus"),
        "n_requests": meta.get("n_requests"),
        "concurrency": meta.get("concurrency"),
        "repeats": meta.get("repeats", summary.get("trials")),
        "litellm_num_workers": meta.get("litellm_num_workers", 1),
        "harness_commit": meta.get("harness_commit"),
        # Repeated with corrected settings; the rerun named here replaces it on the chart.
        "superseded_by": meta.get("superseded_by"),
        "superseded_note": meta.get("superseded_note"),
        "gateways": {},
    }
    for gw in ordered(g for g in (summary.get("latency") or {}) if g != "baseline"):
        lat = (summary.get("latency") or {}).get(gw)
        if not lat:
            continue
        res = (summary.get("resources") or {}).get(gw) or {}
        cap = (summary.get("capacity") or {}).get(gw) or {}
        variants = {k: v for k, v in lat.items() if v and v.get("ok")}
        rec["gateways"][gw] = {
            "image": (res.get("image") or {}).get("image"),
            "version": (res.get("image") or {}).get("version") or None,
            "digest": (res.get("image") or {}).get("digest"),
            "image_mb": dig(res, "image", "compressed_mb"),
            "image_disk_mb": dig(res, "image", "size_mb"),
            "startup_s": dig(res, "startup", "startup_s"),
            "idle_mem_mb": dig(res, "resources", "idle_mem_mb"),
            # older summary.json files predate the max(idle, under-load) rule in summarize.py
            "peak_mem_mb": max(v for v in (dig(res, "resources", "idle_mem_mb"),
                                           dig(res, "resources", "under_load", "peak_mem_mb"), 0)
                               if isinstance(v, (int, float))) or None,
            "avg_cpu_pct": dig(res, "resources", "under_load", "avg_cpu_pct"),
            "load_rps": dig(res, "resources", "load_rps"),
            "rps_per_cpu_pct": res.get("rps_per_cpu_pct"),
            "peak_rps": cap.get("peak_rps"),
            "chat_p50_ms": dig(variants, "chat/nonstream", "p50"),
            "chat_p90_ms": dig(variants, "chat/nonstream", "p90"),
            "chat_p99_ms": dig(variants, "chat/nonstream", "p99"),
            "chat_rps": dig(variants, "chat/nonstream", "rps"),
            "chat_overhead_p50_ms": dig(variants, "chat/nonstream", "overhead_p50"),
            "chat_stream_ttft_p50_ms": dig(variants, "chat/stream", "ttft_p50"),
            "chat_stream_p50_ms": dig(variants, "chat/stream", "p50"),
            "chat_stream_p99_ms": dig(variants, "chat/stream", "p99"),
            "chat_stream_rps": dig(variants, "chat/stream", "rps"),
            "responses_p50_ms": dig(variants, "responses/nonstream", "p50"),
            "responses_p90_ms": dig(variants, "responses/nonstream", "p90"),
            "responses_p99_ms": dig(variants, "responses/nonstream", "p99"),
            "responses_rps": dig(variants, "responses/nonstream", "rps"),
            "responses_stream_ttft_p50_ms": dig(variants, "responses/stream", "ttft_p50"),
            "responses_stream_p50_ms": dig(variants, "responses/stream", "p50"),
            "responses_stream_p99_ms": dig(variants, "responses/stream", "p99"),
            "responses_stream_rps": dig(variants, "responses/stream", "rps"),
            "messages_p50_ms": dig(variants, "messages/nonstream", "p50"),
            "messages_p90_ms": dig(variants, "messages/nonstream", "p90"),
            "messages_p99_ms": dig(variants, "messages/nonstream", "p99"),
            "messages_rps": dig(variants, "messages/nonstream", "rps"),
            "messages_stream_ttft_p50_ms": dig(variants, "messages/stream", "ttft_p50"),
            "messages_stream_p50_ms": dig(variants, "messages/stream", "p50"),
            "messages_stream_p99_ms": dig(variants, "messages/stream", "p99"),
            "messages_stream_rps": dig(variants, "messages/stream", "rps"),
            "variants_served": f"{len(variants)}/{len(lat)}",
            # Not re-measured in this run: values carried over from an earlier run.
            "copied_from": (meta.get("copied_gateways") or {}).get(gw),
        }
    return rec


def fmt(v, dp=1):
    if v is None:
        return "—"
    if isinstance(v, float) and v >= 1000:
        return f"{v:,.0f}"
    return f"{v:,.{dp}f}" if isinstance(v, float) else f"{v:,}"


def short_date(iso):
    return iso[:10]


# ── SVG chart ─────────────────────────────────────────────────────────────────
def nice_log_ticks(lo, hi):
    """1-2-5 ticks covering [lo, hi] on a log10 axis."""
    ticks = []
    e = math.floor(math.log10(lo))
    while 10 ** e <= hi * 1.0001:
        for m in (1, 2, 5):
            v = m * 10 ** e
            if lo * 0.999 <= v <= hi * 1.001:
                ticks.append(v)
        e += 1
    return ticks


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def tick_label(v):
    return f"{v:g}" if v < 1000 else f"{v/1000:g}k"


ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]


def run_labels(runs):
    """Compact x-axis labels: day.roman-month ("28.IX"), the year appended where it changes
    from the previous run, and the time as a second line for runs that share a day."""
    days = [short_date(r["date"]) for r in runs]
    out = []
    for i, (r, d) in enumerate(zip(runs, days)):
        dt = datetime.strptime(d, "%Y-%m-%d")
        day = f"{dt.day}.{ROMAN[dt.month - 1]}"
        if i and days[i - 1][:4] != d[:4]:
            day += f".{dt:%y}"
        out.append((day, r["date"][11:16] if days.count(d) > 1 else None))
    return out


def panel(x0, y0, w, h, title, unit, runs, key, lower_better):
    """One small-multiple: log-y line chart of `key` per gateway over runs."""
    pad_l, pad_r, pad_t, pad_b = 44, 70, 44, 34
    px, py = x0 + pad_l, y0 + pad_t
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b

    series = {}
    for gw in ordered(g for r in runs for g in r["gateways"]):
        pts = [(i, r["gateways"].get(gw, {}).get(key)) for i, r in enumerate(runs)]
        pts = [(i, v) for i, v in pts if isinstance(v, (int, float)) and v > 0]
        if pts:
            series[gw] = pts
    vals = [v for pts in series.values() for _, v in pts]
    out = [f'<text x="{px}" y="{y0 + 16}" class="ttl">{esc(title)}</text>',
           f'<text x="{px}" y="{y0 + 31}" class="sub">'
           f'{esc(unit)} · log scale · {"lower" if lower_better else "higher"} is better</text>']
    if not vals:
        out.append(f'<text x="{px + pw / 2}" y="{py + ph / 2}" class="sub" text-anchor="middle">no data</text>')
        return "\n".join(out)

    lo, hi = min(vals), max(vals)
    steps = nice_log_ticks(10 ** math.floor(math.log10(lo)), 10 ** math.ceil(math.log10(hi)))
    lo_e = max(t for t in steps if t <= lo * 1.0001)
    hi_e = min(t for t in steps if t >= hi * 0.9999)
    if lo_e == hi_e:
        hi_e *= 10
    ly = lambda v: py + ph - (math.log10(v) - math.log10(lo_e)) / (math.log10(hi_e) - math.log10(lo_e)) * ph
    n = len(runs)
    lx = lambda i: px + (pw / 2 if n == 1 else i * pw / (n - 1))

    for t in nice_log_ticks(lo_e, hi_e):
        y = ly(t)
        out.append(f'<line x1="{px}" y1="{y:.1f}" x2="{px + pw}" y2="{y:.1f}" class="grid"/>')
        out.append(f'<text x="{px - 6}" y="{y + 3:.1f}" class="tick" text-anchor="end">{tick_label(t)}</text>')
    out.append(f'<line x1="{px}" y1="{py + ph}" x2="{px + pw}" y2="{py + ph}" class="axis"/>')
    labels = run_labels(runs)
    # thin to every k-th label, counted back from the latest run so it is always labelled
    widest = max(sum(3.2 if c in "I.:1" else 6.2 for c in s) for pair in labels for s in pair if s) + 6
    stride = 1 if n == 1 else math.ceil(widest / (pw / (n - 1)))
    for i, (day, time) in enumerate(labels):
        if (n - 1 - i) % stride:
            continue
        out.append(f'<text x="{lx(i):.1f}" y="{py + ph + 16}" class="tick" text-anchor="middle">{day}</text>')
        if time:
            out.append(f'<text x="{lx(i):.1f}" y="{py + ph + 28}" class="tick" text-anchor="middle">{time}</text>')

    # end labels, de-overlapped top-to-bottom
    ends = []
    for gw, pts in series.items():
        path = " ".join(f'{"M" if k == 0 else "L"}{lx(i):.1f},{ly(v):.1f}' for k, (i, v) in enumerate(pts))
        out.append(f'<path d="{path}" class="line" stroke="{color(gw)}"/>')
        for i, v in pts:
            out.append(f'<circle cx="{lx(i):.1f}" cy="{ly(v):.1f}" r="4" fill="{color(gw)}" class="dot"/>')
        i, v = pts[-1]
        ends.append([ly(v), gw, v, lx(i)])
    ends.sort()
    for k in range(1, len(ends)):
        ends[k][0] = max(ends[k][0], ends[k - 1][0] + 13)
    for k in range(len(ends) - 2, -1, -1):  # push back up if we ran off the bottom
        ends[k][0] = min(ends[k][0], ends[k + 1][0] - 13)
    for y, gw, v, x in ends:
        out.append(f'<text x="{px + pw + 8}" y="{y + 4:.1f}" class="lbl">'
                   f'<tspan fill="{color(gw)}">●</tspan> {fmt(float(v), 2 if v < 10 else 1 if v < 100 else 0)}</text>')
    return "\n".join(out)


def build_svg(runs, instance_type, path):
    cols, rows = 4, 2
    W, PH = 1400, 262
    top = 88
    H = top + rows * PH + 16
    legend = "".join(
        f'<g transform="translate({16 + k * 110},64)"><circle cx="6" cy="-4" r="5" fill="{color(gw)}"/>'
        f'<text x="16" y="0" class="lg">{label(gw)}</text></g>'
        for k, gw in enumerate(ordered(g for r in runs for g in r["gateways"])))
    first, last = short_date(runs[0]["date"]), short_date(runs[-1]["date"])
    sub = (f"{len(runs)} run{'s' if len(runs) != 1 else ''} on AWS {instance_type} · {first} → {last} · "
           "latest public Docker image of each gateway · same mock backend, so numbers are gateway overhead")
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           'font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif">',
           '<style>.ttl{font-size:13px;font-weight:600;fill:#0b0b0b}.sub{font-size:10.5px;fill:#52514e}'
           '.tick{font-size:10.5px;fill:#52514e}.lbl{font-size:11px;fill:#0b0b0b}.lg{font-size:12px;fill:#0b0b0b}'
           '.grid{stroke:#e6e6e3;stroke-width:1}.axis{stroke:#c3c2b7;stroke-width:1}'
           '.line{fill:none;stroke-width:2;stroke-linejoin:round;stroke-linecap:round}'
           '.dot{stroke:#fcfcfb;stroke-width:2}.h1{font-size:17px;font-weight:700;fill:#0b0b0b}</style>',
           f'<rect width="{W}" height="{H}" fill="#fcfcfb"/>',
           '<text x="16" y="26" class="h1">AI gateway benchmark over time</text>',
           f'<text x="16" y="42" class="sub">{esc(sub)}</text>',
           legend]
    pw = (W - 32) / cols
    for k, (key, title, unit, lower) in enumerate(METRICS):
        cx, cy = 16 + (k % cols) * pw, top + (k // cols) * PH
        out.append(panel(cx, cy, pw, PH, title, unit, runs, key, lower))
    out.append("</svg>")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("\n".join(out))


def build_all_metrics_svg(runs, instance_type, path):
    cols = 4
    W, PH, SEC_H = 1400, 248, 34
    top = 92
    H = top + len(ALL_METRIC_GROUPS) * (SEC_H + PH) + 16
    legend = "".join(
        f'<g transform="translate({16 + k * 110},64)"><circle cx="6" cy="-4" r="5" fill="{color(gw)}"/>'
        f'<text x="16" y="0" class="lg">{label(gw)}</text></g>'
        for k, gw in enumerate(ordered(g for r in runs for g in r["gateways"])))
    first, last = short_date(runs[0]["date"]), short_date(runs[-1]["date"])
    sub = (f"{len(runs)} run{'s' if len(runs) != 1 else ''} on AWS {instance_type} · {first} → {last} · "
           "all measured dialects, streaming & non-streaming latency, throughput, CPU, memory and footprint")
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           'font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif">',
           '<style>.ttl{font-size:13px;font-weight:600;fill:#0b0b0b}.sub{font-size:10.5px;fill:#52514e}'
           '.tick{font-size:10.5px;fill:#52514e}.lbl{font-size:11px;fill:#0b0b0b}.lg{font-size:12px;fill:#0b0b0b}'
           '.sec{font-size:14px;font-weight:700;fill:#2b2b29}.div{stroke:#e6e6e3;stroke-width:1}'
           '.grid{stroke:#e6e6e3;stroke-width:1}.axis{stroke:#c3c2b7;stroke-width:1}'
           '.line{fill:none;stroke-width:2;stroke-linejoin:round;stroke-linecap:round}'
           '.dot{stroke:#fcfcfb;stroke-width:2}.h1{font-size:17px;font-weight:700;fill:#0b0b0b}</style>',
           f'<rect width="{W}" height="{H}" fill="#fcfcfb"/>',
           '<text x="16" y="26" class="h1">AI gateway benchmark over time — all metrics</text>',
           f'<text x="16" y="42" class="sub">{esc(sub)}</text>',
           legend]
    pw = (W - 32) / cols
    for g_idx, (sec_title, metrics) in enumerate(ALL_METRIC_GROUPS):
        sy = top + g_idx * (SEC_H + PH)
        out.append(f'<line x1="16" y1="{sy}" x2="{W - 16}" y2="{sy}" class="div"/>')
        out.append(f'<text x="16" y="{sy + 22}" class="sec">{esc(sec_title)}</text>')
        py = sy + SEC_H
        for k, (key, title, unit, lower) in enumerate(metrics):
            cx = 16 + (k % cols) * pw
            out.append(panel(cx, py, pw, PH, title, unit, runs, key, lower))
    out.append("</svg>")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("\n".join(out))


# ── Markdown ──────────────────────────────────────────────────────────────────
def run_table(rec):
    """Markdown table for one run; rows carried over from an earlier run are footnoted."""
    L = ["| Gateway | Version | Image | p50 (ms) | p99 (ms) | Peak req/s | Peak RAM (MB) | Cold start (s) | Image (MB) | Variants |",
         "|---|---|---|--:|--:|--:|--:|--:|--:|:-:|"]
    carried = []
    for gw, g in rec["gateways"].items():
        img = (g.get("image") or "?").split("@")[0]
        mark = ""
        if g.get("copied_from"):
            mark = " †"
            carried.append(f"{label(gw)} (from `{g['copied_from']}`)")
        L.append(f"| {label(gw)}{mark} | {g.get('version') or '—'} | `{img}` | {fmt(g['chat_p50_ms'], 2)} | {fmt(g['chat_p99_ms'], 2)} | "
                 f"{fmt(g['peak_rps'], 0)} | {fmt(g['peak_mem_mb'])} | {fmt(g['startup_s'], 2)} | "
                 f"{fmt(g['image_mb'])} | {g['variants_served']} |")
    if carried:
        L += ["", "† not re-measured in this run — values carried over from an earlier run on the "
              "same hardware and load: " + ", ".join(carried) + "."]
    return "\n".join(L)


def run_caption(rec):
    return (f"`{rec['run']}` · {short_date(rec['date'])} · AWS **{rec['instance_type']}** "
            f"({rec['cpus']} vCPU) · N={fmt(rec['n_requests'])} per variant · c={rec['concurrency']} · "
            f"{rec['repeats']} trial(s) · LiteLLM workers={rec['litellm_num_workers']}")


def write_history_md(records, path):
    L = ["# Run history", "",
         "Newest first. Latency is chat/completions non-streaming, median across trials. "
         "Peak req/s comes from the capacity sweep, RAM from `docker stats` under sustained load. "
         "Raw data for each run is in the directory named after it; `history.json` holds the same "
         "numbers in machine-readable form.", "",
         "![History chart](charts/history.svg)", "",
         "Looking for every dialect and metric over time? See [all 32 metrics over time](ALL_METRICS.md) "
         "([SVG](charts/history-all.svg)).", ""]
    for rec in reversed(records):
        L += [f"## {short_date(rec['date'])} — {rec['run']}", "", run_caption(rec), ""]
        if rec.get("superseded_by"):
            L += [f"> **Superseded by `{rec['superseded_by']}`, not charted.** "
                  f"{rec.get('superseded_note') or ''}".rstrip(), ""]
        L += [run_table(rec), "",
              f"Full tables: [`{rec['run']}/summary.md`]({rec['run']}/summary.md)", ""]
    with open(path, "w") as f:
        f.write("\n".join(L))


def write_all_metrics_md(charted, inst, path):
    n_panels = sum(len(ms) for _, ms in ALL_METRIC_GROUPS)
    L = ["# All benchmark metrics over time", "",
         f"All {n_panels} measured metrics across the {len(charted)} charted runs on AWS **{inst}** "
         "(excluding superseded runs). Includes all three API dialects (`/v1/chat/completions`, "
         "`/v1/responses`, `/v1/messages`) in both streaming and non-streaming modes, plus capacity "
         "sweep throughput, CPU usage and efficiency, peak RAM, cold start, and compressed/on-disk image size.", "",
         "![All metrics over time](charts/history-all.svg)", "",
         "Raw SVG: [charts/history-all.svg](charts/history-all.svg) · "
         "headline summary & run tables: [HISTORY.md](HISTORY.md) · "
         "machine-readable: [history.json](history.json)", ""]
    with open(path, "w") as f:
        f.write("\n".join(L))


def update_readme(latest, n_runs):
    if not os.path.isfile(README):
        return
    with open(README) as f:
        text = f.read()
    if MARK_START not in text or MARK_END not in text:
        return
    block = "\n".join([MARK_START,
                       "![History chart](results/charts/history.svg)", "",
                       MOVE_NOTE, "",
                       f"Latest run — {run_caption(latest)}", "",
                       run_table(latest), "",
                       f"All {n_runs} runs: [results/HISTORY.md](results/HISTORY.md) · "
                       "all metrics chart: [results/ALL_METRICS.md](results/ALL_METRICS.md) "
                       "([SVG](results/charts/history-all.svg)) · "
                       "machine-readable: [results/history.json](results/history.json)",
                       MARK_END])
    head, rest = text.split(MARK_START, 1)
    _, tail = rest.split(MARK_END, 1)
    with open(README, "w") as f:
        f.write(head + block + tail)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--instance-type", help="hardware to chart (default: the latest run's)")
    args = ap.parse_args()

    records = []
    for sp in sorted(glob.glob(os.path.join(RESULTS, "*", "summary.json"))):
        stamp = os.path.basename(os.path.dirname(sp))
        s = load(sp)
        if s:
            records.append(record(stamp, s))
    if not records:
        raise SystemExit("no results/*/summary.json found")
    records.sort(key=lambda r: r["date"])

    with open(os.path.join(RESULTS, "history.json"), "w") as f:
        json.dump(records, f, indent=2)

    inst = args.instance_type or records[-1]["instance_type"]
    charted = [r for r in records if r["instance_type"] == inst and not r.get("superseded_by")]
    build_svg(charted, inst, os.path.join(RESULTS, "charts", "history.svg"))
    build_all_metrics_svg(charted, inst, os.path.join(RESULTS, "charts", "history-all.svg"))
    write_history_md(records, os.path.join(RESULTS, "HISTORY.md"))
    write_all_metrics_md(charted, inst, os.path.join(RESULTS, "ALL_METRICS.md"))
    update_readme(records[-1], len(records))
    print(f"history: {len(records)} runs ({len(charted)} charted on {inst}) -> results/history.json, "
          "results/charts/history.svg, results/charts/history-all.svg, results/HISTORY.md, results/ALL_METRICS.md")


if __name__ == "__main__":
    main()
