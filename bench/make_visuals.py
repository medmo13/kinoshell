"""Generate kinoshell_demo.png combining real FFV1-decoded frames, compression curve, and latencies."""
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import numpy as np

ROOT = Path("/home/mohammed/Codes/kinoshell")
ART = Path("/home/mohammed/.gemini/antigravity/brain/8655196f-8917-4b29-9117-25e800dd54fc")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "#0d1117",
    "axes.facecolor": "#161b22",
    "text.color": "#e6edf3",
    "axes.labelcolor": "#c9d1d9",
    "xtick.color": "#9da7b3",
    "ytick.color": "#c9d1d9",
    "axes.edgecolor": "#30363d",
})

fig = plt.figure(figsize=(15.4, 8.2), facecolor="#0d1117")
gs = fig.add_gridspec(2, 3, height_ratios=[1.12, 0.96], hspace=0.35, wspace=0.26, left=0.055, right=0.975, top=0.91, bottom=0.10)

# Row 1: Three actual FFV1-decoded PNG frames from out/demo.db
frames = [
    ("out/frames/frame_2.png", "(a) Frame #2 — t=101 ms  (9.5 KB, 130.9x)"),
    ("out/frames/frame_8.png", "(b) Frame #8 — FTS5 hit 'panic'  (15.3 KB, 81.5x)"),
    ("out/frames/frame_10.png", "(c) Frame #10 — Final state  (18.1 KB, 68.8x)"),
]
for idx, (rel, title) in enumerate(frames):
    ax = fig.add_subplot(gs[0, idx])
    img = mpimg.imread(ROOT / rel)
    ax.imshow(img)
    col = "#fb7185" if idx == 1 else "#e6edf3"
    ax.set_title(title, fontsize=10.8, fontweight="bold", color=col, pad=8)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(True)
        sp.set_color("#e11d48" if idx == 1 else "#30363d")
        sp.set_linewidth(2.0 if idx == 1 else 1.0)

# Row 2 left/middle: Per-frame FFV1 packet size & compression ratio
ax_c = fig.add_subplot(gs[1, 0:2])
fids = np.arange(1, 11)
ffv1_kb = np.array([7324, 9507, 10072, 10510, 11210, 11930, 12593, 15266, 15865, 18079]) / 1024.0
ratios = 1244160.0 / (ffv1_kb * 1024.0)

bars = ax_c.bar(fids, ratios, color=["#e11d48" if f in (8, 9, 10) else "#3b82f6" for f in fids], width=0.62, edgecolor="#0d1117")
ax_c.axhline(101.6, color="#22c55e", linestyle="--", linewidth=1.4, label="Session mean: 101.6x (12.44 MB -> 122.4 KB)")
for f, r, kb in zip(fids, ratios, ffv1_kb):
    if 74 < r < 100:
        ax_c.text(f, r - 6.0, f"{r:.0f}x\n({kb:.1f}K)", ha="center", va="top", fontsize=7.6, color="#ffffff", fontweight="bold")
    else:
        ax_c.text(f, r + 3.5, f"{r:.0f}x\n({kb:.1f}K)", ha="center", va="bottom", fontsize=7.8, color="#e6edf3")
ax_c.set_xticks(fids)
ax_c.set_xticklabels([f"#{f}" for f in fids], fontsize=9.2)
ax_c.set_ylim(0, 205)
ax_c.set_ylabel("Lossless compression ratio (raw / FFV1)", fontsize=9.5)
ax_c.set_xlabel("Recorded frame ID (red = FTS5 MATCH 'panic'; entire SQLite .db = 172 KiB)", fontsize=9.3)
ax_c.set_title("(d) Per-frame RFC 9043 FFV1 v3.4 CRC-32 compression (960x432 RGB8)", fontsize=11.0, fontweight="bold", color="#f5e9ec", pad=8)
ax_c.legend(loc="upper right", frameon=True, facecolor="#0d1117", edgecolor="#30363d", fontsize=8.8)
ax_c.grid(axis="y", color="#21262d", linestyle="--", linewidth=0.7)
ax_c.set_axisbelow(True)

# Row 2 right: Measured 30-run median latencies
ax_t = fig.add_subplot(gs[1, 2])
t_labels = ["diff #2 #8", "info", "FTS5 'panic'", "FFV1 -> PNG"]
t_vals = [1.17, 1.32, 1.35, 13.98]
t_cols = ["#22c55e", "#3b82f6", "#e11d48", "#f59e0b"]
yy = np.arange(len(t_labels))
ax_t.barh(yy, t_vals, color=t_cols, height=0.56, edgecolor="#0d1117")
ax_t.set_yticks(yy)
ax_t.set_yticklabels(t_labels, fontsize=9.5)
ax_t.invert_yaxis()
ax_t.set_xlim(0, 18.2)
ax_t.set_xlabel("Median wall time (ms, 30 runs)", fontsize=9.3)
ax_t.set_title("(e) Query & CRC-verified export", fontsize=11.0, fontweight="bold", color="#f5e9ec", pad=8)
ax_t.grid(axis="x", color="#21262d", linestyle="--", linewidth=0.7)
ax_t.set_axisbelow(True)
for yi, v in zip(yy, t_vals):
    ax_t.text(v + 0.3, yi, f"{v:.2f} ms", va="center", ha="left", fontsize=9.0, fontweight="bold", color="#e6edf3")

out_art = ART / "kinoshell_demo.png"
fig.savefig(out_art, dpi=180, facecolor="#0d1117")
fig.savefig(ROOT / "out" / "kinoshell_demo.png", dpi=180, facecolor="#0d1117")
plt.close(fig)
print("Saved:", out_art)
