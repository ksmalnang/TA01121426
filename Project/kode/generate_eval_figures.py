"""Generate publication-quality vector PDF figures for Bab V (Subbab 5.9).

Reads raw evaluation JSON reports directly (no hand-transcribed numbers) and
exports exact-width (16.0 cm) vector PDFs with embedded TrueType fonts
(pdf.fonttype=42) plus optional PNG previews for visual inspection.
"""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

# Paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
FIGURES_DIR = PROJECT_DIR / "figures"
REPORTS_ROOT = Path(
    r"C:\Users\kusum\Downloads\ZED\ThesisProject\Passistant_EXP110126\src\eval\reports"
)

RUN_FILES = {
    "eval30_v2": {
        "similarity": REPORTS_ROOT / "202612140334/20261213_202457_20261213_221650_similarity.json",
        "rrf": REPORTS_ROOT / "202612140344/20261213_203409_20261213_221650_rrf.json",
        "reranker": REPORTS_ROOT / "202612140355/20261213_204438_20261213_221650_reranker.json",
    },
    "eval30_v3": {
        "similarity": REPORTS_ROOT / "202612141651/20261214_095128_20261213_221650_similarity.json",
        "rrf": REPORTS_ROOT / "202612141651/20261214_095551_20261213_221650_rrf.json",
        "reranker": REPORTS_ROOT / "202612141651/20261214_100027_20261213_221650_reranker.json",
    },
    "eval5": {
        "similarity": REPORTS_ROOT / "202612142328/20261214_162831_20261214_230021_similarity.json",
        "rrf": REPORTS_ROOT / "202612142328/20261214_162923_20261214_230021_rrf.json",
        "reranker": REPORTS_ROOT / "202612142328/20261214_163019_20261214_230021_reranker.json",
    },
    "eval15": {
        "similarity": REPORTS_ROOT / "202612150006/20261214_170609_20261214_234630_similarity.json",
        "rrf": REPORTS_ROOT / "202612150006/20261214_170750_20261214_234630_rrf.json",
        "reranker": REPORTS_ROOT / "202612150006/20261214_170930_20261214_234630_reranker.json",
    },
}

# Okabe-Ito colorblind-safe palette with redundant hatch & marker cues
STRATEGIES = ["similarity", "rrf", "reranker"]
STRAT_LABELS = {
    "similarity": "Similarity",
    "rrf": "RRF",
    "reranker": "Reranker",
}
STRAT_COLORS = {
    "similarity": "#0072B2",  # Blue
    "rrf": "#009E73",         # Bluish green
    "reranker": "#D55E00",    # Vermilion
}
STRAT_HATCHES = {
    "similarity": "",
    "rrf": "///",
    "reranker": "...",
}
STRAT_MARKERS = {
    "similarity": "o",
    "rrf": "s",
    "reranker": "^",
}

TEXT_WIDTH_IN = 16.0 / 2.54  # 16.0 cm exact thesis \linewidth (A4 - 3cm inner - 2cm outer)


def fmt_id(val: float, digits: int = 2) -> str:
    """Format decimal using Indonesian comma convention with standard half-up rounding."""
    q = Decimal(10) ** -digits
    rounded = Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP)
    return f"{rounded:.{digits}f}".replace(".", ",")


def load_reports() -> dict[str, dict[str, dict]]:
    loaded: dict[str, dict[str, dict]] = {}
    for batch, strat_map in RUN_FILES.items():
        loaded[batch] = {}
        for strat, path in strat_map.items():
            loaded[batch][strat] = json.loads(path.read_text(encoding="utf-8"))
    return loaded


def apply_style() -> None:
    mpl.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": ["Times New Roman", "DejaVu Serif"],
            "font.size": 8.5,
            "axes.titlesize": 9.0,
            "axes.titleweight": "bold",
            "axes.labelsize": 8.5,
            "xtick.labelsize": 8.0,
            "ytick.labelsize": 8.0,
            "legend.fontsize": 8.0,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.linewidth": 0.7,
            "axes.edgecolor": "#333333",
            "xtick.color": "#222222",
            "ytick.color": "#222222",
            "text.color": "#111111",
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "savefig.facecolor": "white",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "hatch.linewidth": 0.6,
        }
    )


def make_figure_1(data: dict[str, dict[str, dict]], preview_dir: Path | None = None) -> None:
    """Figure 1: Aggregate RAGAS comparison on eval30_v3 (N=30) and eval15 (N=15)."""
    fig, axes = plt.subplots(
        1,
        2,
        figsize=(TEXT_WIDTH_IN, 2.95),
        sharey=True,
        layout="constrained",
    )

    metrics = [
        ("context_recall", "Context\nRecall"),
        ("faithfulness", "Faithfulness"),
        ("factual_correctness(mode=f1)", "Factual\nCorrectness (F1)"),
    ]
    panels = [
        ("eval30_v3", "(a) eval30_v3 (N = 30; CR n = 26)"),
        ("eval15", "(b) eval15 (N = 15, penilai lintas keluarga)"),
    ]

    x = np.arange(len(metrics))
    width = 0.25

    for ax, (batch, title) in zip(axes, panels, strict=True):
        ax.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
        ax.set_axisbelow(True)

        for idx, strat in enumerate(STRATEGIES):
            offset = (idx - 1) * width
            means = [data[batch][strat]["aggregate"]["metrics"][mk]["mean"] for mk, _ in metrics]
            bars = ax.bar(
                x + offset,
                means,
                width=width * 0.92,
                color=STRAT_COLORS[strat],
                edgecolor="#222222",
                linewidth=0.6,
                hatch=STRAT_HATCHES[strat],
                label=STRAT_LABELS[strat],
                zorder=3,
            )
            for bar, val in zip(bars, means, strict=True):
                ax.text(
                    bar.get_x() + bar.get_width() / 2.0,
                    val + 0.022,
                    fmt_id(val, 2),
                    ha="center",
                    va="bottom",
                    fontsize=7.2,
                    color="#111111",
                )

        ax.set_title(title, pad=8)
        ax.set_xticks(x)
        ax.set_xticklabels([lbl for _, lbl in metrics])
        ax.set_ylim(0.0, 1.13)
        ax.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
        ax.set_yticklabels([fmt_id(v, 1) for v in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])

    axes[0].set_ylabel("Skor Rata-Rata RAGAS (0–1)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="outside lower center",
        ncol=3,
        frameon=False,
        columnspacing=1.8,
        handlelength=2.0,
    )

    out_pdf = FIGURES_DIR / "evaluasi-strategi-bab5.pdf"
    fig.savefig(out_pdf, format="pdf", dpi=300)
    if preview_dir is not None:
        fig.savefig(preview_dir / "evaluasi-strategi-bab5.png", format="png", dpi=300)
    plt.close(fig)


def make_figure_2(data: dict[str, dict[str, dict]], preview_dir: Path | None = None) -> None:
    """Figure 2: (a) Prompt refinement impact eval30_v2 -> v3; (b) Factual Correctness distribution."""
    fig, axes = plt.subplots(
        1,
        2,
        figsize=(TEXT_WIDTH_IN, 3.15),
        gridspec_kw={"width_ratios": [1.0, 1.25]},
        layout="constrained",
    )

    # --- Panel (a): Connected slope plot eval30_v2 -> eval30_v3 ---
    ax0 = axes[0]
    ax0.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
    ax0.set_axisbelow(True)

    x_pos = np.array([0.0, 1.0])
    for strat in STRATEGIES:
        # Factual Correctness (solid line)
        fc_v2 = data["eval30_v2"][strat]["aggregate"]["metrics"]["factual_correctness(mode=f1)"]["mean"]
        fc_v3 = data["eval30_v3"][strat]["aggregate"]["metrics"]["factual_correctness(mode=f1)"]["mean"]
        ax0.plot(
            x_pos,
            [fc_v2, fc_v3],
            color=STRAT_COLORS[strat],
            marker=STRAT_MARKERS[strat],
            markersize=5.2,
            linewidth=1.6,
            linestyle="-",
            label=STRAT_LABELS[strat],
            zorder=4,
        )
        # Faithfulness (dashed line, hollow markers)
        fth_v2 = data["eval30_v2"][strat]["aggregate"]["metrics"]["faithfulness"]["mean"]
        fth_v3 = data["eval30_v3"][strat]["aggregate"]["metrics"]["faithfulness"]["mean"]
        ax0.plot(
            x_pos,
            [fth_v2, fth_v3],
            color=STRAT_COLORS[strat],
            marker=STRAT_MARKERS[strat],
            markersize=5.0,
            markerfacecolor="white",
            markeredgewidth=1.2,
            linewidth=1.2,
            linestyle="--",
            zorder=3,
        )

    # Direct delta annotations on right side (carefully spaced to avoid overlap)
    fc_offsets = {"reranker": 0.024, "rrf": -0.002, "similarity": -0.028}
    for strat in STRATEGIES:
        fc_v2 = data["eval30_v2"][strat]["aggregate"]["metrics"]["factual_correctness(mode=f1)"]["mean"]
        fc_v3 = data["eval30_v3"][strat]["aggregate"]["metrics"]["factual_correctness(mode=f1)"]["mean"]
        delta = fc_v3 - fc_v2
        ax0.text(
            1.05,
            fc_v3 + fc_offsets[strat],
            f"{fmt_id(fc_v3, 2)} (+{fmt_id(delta, 2)})",
            va="center",
            ha="left",
            fontsize=6.9,
            color=STRAT_COLORS[strat],
            fontweight="bold",
        )

    ax0.text(0.5, 0.965, "Faithfulness (garis putus)", ha="center", va="bottom", fontsize=7.2, color="#333333")
    ax0.text(0.5, 0.435, "Factual Correctness F1 (garis penuh)", ha="center", va="top", fontsize=7.2, color="#333333")

    ax0.set_title("(a) Dampak Perbaikan Prompt (eval30, N = 30)", pad=8)
    ax0.set_xlim(-0.18, 1.56)
    ax0.set_xticks([0.0, 1.0])
    ax0.set_xticklabels(["eval30_v2\n(sebelum)", "eval30_v3\n(sesudah)"])
    ax0.set_ylim(0.35, 1.05)
    ax0.set_yticks([0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
    ax0.set_yticklabels([fmt_id(v, 1) for v in [0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]])
    ax0.set_ylabel("Skor Rata-Rata (0,35–1,00)")

    # --- Panel (b): Boxplot + raw observations of Factual Correctness (F1) ---
    ax1 = axes[1]
    ax1.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
    ax1.set_axisbelow(True)

    rng = np.random.default_rng(20261215)
    positions = [0.0, 0.85, 1.70, 3.00, 3.85, 4.70]
    groups = [
        ("eval30_v3", "similarity"),
        ("eval30_v3", "rrf"),
        ("eval30_v3", "reranker"),
        ("eval15", "similarity"),
        ("eval15", "rrf"),
        ("eval15", "reranker"),
    ]

    for pos, (batch, strat) in zip(positions, groups, strict=True):
        vals = [
            s["scores"]["factual_correctness(mode=f1)"]
            for s in data[batch][strat]["samples"]
            if isinstance(s.get("scores", {}).get("factual_correctness(mode=f1)"), (int, float))
        ]
        bp = ax1.boxplot(
            [vals],
            positions=[pos],
            widths=0.48,
            patch_artist=True,
            showfliers=False,
            whis=(0, 100),  # Full min-max whiskers matching Table 5.x reporting
            medianprops={"color": "#111111", "linewidth": 1.3},
            whiskerprops={"color": "#444444", "linewidth": 0.8},
            capprops={"color": "#444444", "linewidth": 0.8},
            boxprops={
                "facecolor": STRAT_COLORS[strat],
                "alpha": 0.28,
                "edgecolor": STRAT_COLORS[strat],
                "linewidth": 1.0,
            },
            zorder=2,
        )
        # Overlay jittered raw observations
        jitter = rng.uniform(-0.14, 0.14, size=len(vals))
        ax1.scatter(
            np.full(len(vals), pos) + jitter,
            vals,
            color=STRAT_COLORS[strat],
            marker=STRAT_MARKERS[strat],
            s=13,
            alpha=0.72,
            edgecolors="white",
            linewidths=0.35,
            zorder=3,
        )
        # Overlay mean diamond
        mean_val = float(np.mean(vals))
        ax1.scatter(
            [pos],
            [mean_val],
            color="#111111",
            marker="D",
            s=22,
            edgecolors="white",
            linewidths=0.5,
            zorder=5,
        )

    ax1.axvline(2.35, color="#AAAAAA", linestyle=":", linewidth=0.9, zorder=1)
    ax1.set_title("(b) Sebaran Factual Correctness (F1) per Pertanyaan", pad=8)
    ax1.set_xticks([0.85, 3.85])
    ax1.set_xticklabels(["eval30_v3 (N = 30)", "eval15 (N = 15)"])
    ax1.set_xlim(-0.55, 5.25)
    ax1.set_ylim(-0.05, 1.08)
    ax1.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax1.set_yticklabels([fmt_id(v, 1) for v in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
    ax1.set_ylabel("Factual Correctness (F1)")

    # Shared legend at bottom
    handles = [
        mpl.lines.Line2D(
            [0], [0], color=STRAT_COLORS[s], marker=STRAT_MARKERS[s],
            linewidth=1.5, markersize=5, label=STRAT_LABELS[s]
        )
        for s in STRATEGIES
    ]
    handles.append(
        mpl.lines.Line2D(
            [0], [0], color="none", marker="D", markerfacecolor="#111111",
            markeredgecolor="white", markersize=5.5, label="Rerata"
        )
    )
    fig.legend(
        handles=handles,
        loc="outside lower center",
        ncol=4,
        frameon=False,
        columnspacing=1.5,
        handlelength=1.8,
    )

    out_pdf = FIGURES_DIR / "evaluasi-dampak-sebaran-bab5.pdf"
    fig.savefig(out_pdf, format="pdf", dpi=300)
    if preview_dir is not None:
        fig.savefig(preview_dir / "evaluasi-dampak-sebaran-bab5.png", format="png", dpi=300)
    plt.close(fig)


def make_figure_retrieval(data: dict[str, dict[str, dict]], preview_dir: Path | None = None) -> None:
    """Dedicated Retrieval Figure (Subbab 5.9.3): Context Recall & Context Budget."""
    fig, axes = plt.subplots(
        1,
        2,
        figsize=(TEXT_WIDTH_IN, 3.05),
        gridspec_kw={"width_ratios": [1.15, 1.0]},
        layout="constrained",
    )

    # --- Panel (a): Context Recall across all 4 sweeps ---
    ax0 = axes[0]
    ax0.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
    ax0.set_axisbelow(True)

    batches = [
        ("eval30_v2", "eval30_v2\n(n=26)"),
        ("eval30_v3", "eval30_v3\n(n=26)"),
        ("eval5", "eval5\n(n=5)"),
        ("eval15", "eval15\n(n=15)"),
    ]
    x = np.arange(len(batches))
    width = 0.26

    for idx, strat in enumerate(STRATEGIES):
        offset = (idx - 1) * width
        vals = [data[b][strat]["aggregate"]["metrics"]["context_recall"]["mean"] for b, _ in batches]
        bars = ax0.bar(
            x + offset,
            vals,
            width=width * 0.90,
            color=STRAT_COLORS[strat],
            edgecolor="#222222",
            linewidth=0.6,
            hatch=STRAT_HATCHES[strat],
            label=STRAT_LABELS[strat],
            zorder=3,
        )
        for bar, val in zip(bars, vals, strict=True):
            ax0.text(
                bar.get_x() + bar.get_width() / 2.0,
                val + 0.022,
                fmt_id(val, 2),
                ha="center",
                va="bottom",
                fontsize=6.4,
                color="#111111",
            )

    ax0.set_title("(a) Context Recall pada Empat Rangkaian (top_k = 10)", pad=8)
    ax0.set_xticks(x)
    ax0.set_xticklabels([lbl for _, lbl in batches])
    ax0.set_ylim(0.0, 1.15)
    ax0.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax0.set_yticklabels([fmt_id(v, 1) for v in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
    ax0.set_ylabel("Context Recall Rata-Rata (0–1)")
    ax0.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, -0.34),
        ncol=3,
        frameon=False,
        columnspacing=1.0,
        handlelength=1.6,
        fontsize=7.6,
    )

    # --- Panel (b): Final context composition (chunk origin + char budget) on eval30_v3 & eval15 ---
    ax1 = axes[1]
    ax1.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
    ax1.set_axisbelow(True)

    positions = [0.0, 0.85, 1.70, 2.95, 3.80, 4.65]
    groups = [
        ("eval30_v3", "similarity"),
        ("eval30_v3", "rrf"),
        ("eval30_v3", "reranker"),
        ("eval15", "similarity"),
        ("eval15", "rrf"),
        ("eval15", "reranker"),
    ]
    vec_means, nbr_means, gr_means, char_k = [], [], [], []
    for batch, strat in groups:
        samples = data[batch][strat]["samples"]
        n = len(samples)
        v_cnt = sum(1 for s in samples for c in s.get("retrieved_chunks", []) if c.get("origin") == "vector")
        n_cnt = sum(1 for s in samples for c in s.get("retrieved_chunks", []) if c.get("origin") == "neighbor")
        g_cnt = sum(1 for s in samples for c in s.get("retrieved_chunks", []) if c.get("origin") == "graph")
        c_mean = np.mean([sum(len(t) for t in s.get("retrieved_contexts", [])) for s in samples])
        vec_means.append(v_cnt / n)
        nbr_means.append(n_cnt / n)
        gr_means.append(g_cnt / n)
        char_k.append(c_mean / 1000.0)

    bar_w = 0.56
    vec_arr = np.array(vec_means)
    nbr_arr = np.array(nbr_means)
    gr_arr = np.array(gr_means)

    ax1.bar(
        positions, vec_arr, width=bar_w,
        color="#56B4E9", edgecolor="#222222", linewidth=0.6,
        label="Vektor (utama)", zorder=3,
    )
    ax1.bar(
        positions, nbr_arr, width=bar_w, bottom=vec_arr,
        color="#E69F00", edgecolor="#222222", linewidth=0.6, hatch="///",
        label="Tetangga (±1)", zorder=3,
    )
    ax1.bar(
        positions, gr_arr, width=bar_w, bottom=vec_arr + nbr_arr,
        color="#CC79A7", edgecolor="#222222", linewidth=0.6, hatch="...",
        label="Graf Neo4j", zorder=3,
    )

    for pos, tot, ck in zip(positions, vec_arr + nbr_arr + gr_arr, char_k, strict=True):
        ax1.text(
            pos,
            tot + 0.35,
            f"{fmt_id(tot, 1)}\n({fmt_id(ck, 1)}k)",
            ha="center",
            va="bottom",
            fontsize=6.4,
            color="#111111",
            linespacing=1.05,
        )

    ax1.axvline(2.325, color="#AAAAAA", linestyle=":", linewidth=0.9, zorder=1)
    ax1.set_title("(b) Komposisi Chunk & Panjang Konteks", pad=8)
    ax1.set_xticks(positions)
    ax1.set_xticklabels(["Sim", "RRF", "Rer", "Sim", "RRF", "Rer"], fontsize=7.5)
    ax1.text(0.85, -2.55, "eval30_v3 (N=30)", ha="center", va="top", fontsize=7.5, fontweight="bold")
    ax1.text(3.80, -2.55, "eval15 (N=15)", ha="center", va="top", fontsize=7.5, fontweight="bold")
    ax1.set_xlim(-0.55, 5.20)
    ax1.set_ylim(0.0, 15.6)
    ax1.set_yticks([0, 3, 6, 9, 12, 15])
    ax1.set_ylabel("Rerata Jumlah Chunk / Pertanyaan")
    ax1.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, -0.34),
        ncol=3,
        frameon=False,
        columnspacing=0.8,
        handlelength=1.4,
        fontsize=7.3,
    )

    out_pdf = FIGURES_DIR / "evaluasi-retrieval-bab5.pdf"
    fig.savefig(out_pdf, format="pdf", dpi=300)
    if preview_dir is not None:
        fig.savefig(preview_dir / "evaluasi-retrieval-bab5.png", format="png", dpi=300)
    plt.close(fig)


def main() -> None:
    apply_style()
    data = load_reports()
    preview_dir = Path(
        r"C:\Users\kusum\.gemini\antigravity\brain\de7e5cdf-118b-40b2-893d-7e6b8bac6c82\scratch"
    )
    preview_dir.mkdir(parents=True, exist_ok=True)
    make_figure_retrieval(data, preview_dir=preview_dir)
    make_figure_1(data, preview_dir=preview_dir)
    make_figure_2(data, preview_dir=preview_dir)
    print("Generated vector PDFs in", FIGURES_DIR)


if __name__ == "__main__":
    main()
