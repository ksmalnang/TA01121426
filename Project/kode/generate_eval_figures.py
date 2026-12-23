"""Generate publication-quality vector PDF figures for Bab V (Subbab 5.9).

Reads raw evaluation JSON reports from Passistant_EXP110126 directly (no
hand-transcribed numbers) and exports exact-width (16.0 cm) vector PDFs with
embedded TrueType fonts (pdf.fonttype=42) plus optional PNG previews for visual
inspection.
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

# Pre-revision full sweeps (17-18 Dec 2026, commit 3c33cd0)
PRIOR_RUN_FILES = {
    "eval15": {
        "similarity": REPORTS_ROOT / "20261214_234630/similarity/20261217_083507_20261214_234630_similarity.json",
        "rrf": REPORTS_ROOT / "20261214_234630/rrf/20261217_084639_20261214_234630_rrf.json",
        "reranker": REPORTS_ROOT / "20261214_234630/reranker/20261217_084906_20261214_234630_reranker.json",
    },
    "eval10": {
        "similarity": REPORTS_ROOT / "20261217_153000/similarity/20261217_090539_20261217_153000_similarity.json",
        "rrf": REPORTS_ROOT / "20261217_153000/rrf/20261217_090725_20261217_153000_rrf.json",
        "reranker": REPORTS_ROOT / "20261217_153000/reranker/20261217_090929_20261217_153000_reranker.json",
    },
    "eval20": {
        "similarity": REPORTS_ROOT / "20261217_163514/similarity/20261218_005024_20261217_163514_similarity.json",
        "rrf": REPORTS_ROOT / "20261217_163514/rrf/20261218_005517_20261217_163514_rrf.json",
        "reranker": REPORTS_ROOT / "20261217_163514/reranker/20261218_005942_20261217_163514_reranker.json",
    },
}

# Final 4-metric sweeps (22-23 Dec 2026 UTC/WIB)
FINAL_RUN_FILES = {
    "eval15": {
        "similarity": REPORTS_ROOT / "20261214_234630/similarity/20261222_220940_20261214_234630_similarity.json",
        "rrf": REPORTS_ROOT / "20261214_234630/rrf/20261222_221235_20261214_234630_rrf.json",
        "reranker": REPORTS_ROOT / "20261214_234630/reranker/20261222_221529_20261214_234630_reranker.json",
    },
    "eval10": {
        "similarity": REPORTS_ROOT / "20261217_153000/similarity/20261222_222836_20261217_153000_similarity.json",
        "rrf": REPORTS_ROOT / "20261217_153000/rrf/20261222_223040_20261217_153000_rrf.json",
        "reranker": REPORTS_ROOT / "20261217_153000/reranker/20261222_223250_20261217_153000_reranker.json",
    },
    "eval20": {
        "similarity": REPORTS_ROOT / "20261217_163514/similarity/20261222_215310_20261217_163514_similarity.json",
        "rrf": REPORTS_ROOT / "20261217_163514/rrf/20261222_215751_20261217_163514_rrf.json",
        "reranker": REPORTS_ROOT / "20261217_163514/reranker/20261222_220139_20261217_163514_reranker.json",
    },
}

DATASETS = ["eval15", "eval10", "eval20"]
DATASET_LABELS = {
    "eval15": "eval15\n(N=15)",
    "eval10": "eval10\n(N=10)",
    "eval20": "eval20\n(N=20)",
}

# Multi-turn sweeps (23-24 Dec 2026 UTC/WIB)
MT_RUN_FILES = {
    "mt_sample": {
        "similarity": REPORTS_ROOT / "multiturn_sample_v1/similarity/20261223_004753_multiturn_sample_v1_similarity.json",
        "rrf": REPORTS_ROOT / "multiturn_sample_v1/rrf/20261223_005141_multiturn_sample_v1_rrf.json",
        "reranker": REPORTS_ROOT / "multiturn_sample_v1/reranker/20261223_005520_multiturn_sample_v1_reranker.json",
    },
    "mt10_a": {
        "similarity": REPORTS_ROOT / "multiturn_20261223_202319/similarity/20261223_213658_multiturn_20261223_202319_similarity.json",
        "rrf": REPORTS_ROOT / "multiturn_20261223_202319/rrf/20261223_214416_multiturn_20261223_202319_rrf.json",
        "reranker": REPORTS_ROOT / "multiturn_20261223_202319/reranker/20261223_215115_multiturn_20261223_202319_reranker.json",
    },
    "mt10_b": {
        "similarity": REPORTS_ROOT / "multiturn_20261224_051335/similarity/20261223_221747_multiturn_20261224_051335_similarity.json",
        "rrf": REPORTS_ROOT / "multiturn_20261224_051335/rrf/20261223_222529_multiturn_20261224_051335_rrf.json",
        "reranker": REPORTS_ROOT / "multiturn_20261224_051335/reranker/20261223_223313_multiturn_20261224_051335_reranker.json",
    },
}
MT_DATASETS = ["mt_sample", "mt10_a", "mt10_b"]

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

TEXT_WIDTH_IN = 16.0 / 2.54  # 16.0 cm exact thesis \linewidth


def fmt_id(val: float, digits: int = 2) -> str:
    """Format decimal using Indonesian comma convention with standard half-up rounding."""
    q = Decimal(10) ** -digits
    rounded = Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP)
    return f"{rounded:.{digits}f}".replace(".", ",")


def load_group(file_map: dict[str, dict[str, Path]]) -> dict[str, dict[str, dict]]:
    loaded: dict[str, dict[str, dict]] = {}
    for ds, strat_map in file_map.items():
        loaded[ds] = {}
        for strat, path in strat_map.items():
            loaded[ds][strat] = json.loads(path.read_text(encoding="utf-8"))
    return loaded


def pooled_metric_mean(group: dict[str, dict[str, dict]], strat: str, metric: str) -> float:
    vals = [
        s["scores"][metric]
        for ds in DATASETS
        for s in group[ds][strat]["samples"]
        if isinstance(s.get("scores", {}).get(metric), (int, float))
    ]
    return float(np.mean(vals))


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
            "legend.fontsize": 7.8,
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


def make_figure_retrieval(
    final_data: dict[str, dict[str, dict]],
    preview_dir: Path | None = None,
) -> None:
    """Figure 1 (Subbab 5.9.3): Passage Recall & Final Context Budget across all 3 datasets."""
    fig, axes = plt.subplots(
        1,
        2,
        figsize=(TEXT_WIDTH_IN, 3.20),
        gridspec_kw={"width_ratios": [1.12, 1.12]},
        layout="constrained",
    )

    # --- Panel (a): Deterministic Passage Recall (final context) across datasets + pooled ---
    ax0 = axes[0]
    ax0.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
    ax0.set_axisbelow(True)

    groups_a = [
        ("eval15", "eval15\n(N=15)"),
        ("eval10", "eval10\n(N=10)"),
        ("eval20", "eval20\n(N=20)"),
        ("pooled", "Total\n(N=45)"),
    ]
    x = np.arange(len(groups_a))
    width = 0.28

    for idx, strat in enumerate(STRATEGIES):
        offset = (idx - 1) * width
        vals = [
            pooled_metric_mean(final_data, strat, "passage_recall")
            if key == "pooled"
            else final_data[key][strat]["aggregate"]["metrics"]["passage_recall"]["mean"]
            for key, _ in groups_a
        ]
        bars = ax0.bar(
            x + offset,
            vals,
            width=width * 0.86,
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
                fontsize=5.7,
                color="#111111",
            )

    ax0.axvline(2.5, color="#AAAAAA", linestyle=":", linewidth=0.9, zorder=1)
    ax0.set_title("(a) Passage Recall Konteks Akhir (top_k = 10)", pad=8)
    ax0.set_xticks(x)
    ax0.set_xticklabels([lbl for _, lbl in groups_a], fontsize=7.6)
    ax0.set_ylim(0.0, 1.15)
    ax0.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax0.set_yticklabels([fmt_id(v, 1) for v in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
    ax0.set_ylabel("Passage Recall Rata-Rata (0–1)")
    ax0.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.22),
        ncol=3,
        frameon=False,
        columnspacing=1.0,
        handlelength=1.6,
        fontsize=7.6,
    )

    # --- Panel (b): Final context composition (chunk origin + char budget) on all 3 datasets ---
    ax1 = axes[1]
    ax1.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
    ax1.set_axisbelow(True)

    positions = [0.0, 0.82, 1.64, 2.84, 3.66, 4.48, 5.68, 6.50, 7.32]
    groups_b = [(ds, st) for ds in DATASETS for st in STRATEGIES]

    vec_means, nbr_means, gr_means, char_k = [], [], [], []
    for ds, strat in groups_b:
        samples = final_data[ds][strat]["samples"]
        n = len(samples)
        v_cnt = sum(
            1
            for s in samples
            for c in s.get("retrieved_chunks", [])
            if c.get("in_context", True) and c.get("origin") == "vector"
        )
        n_cnt = sum(
            1
            for s in samples
            for c in s.get("retrieved_chunks", [])
            if c.get("in_context", True) and c.get("origin") == "neighbor"
        )
        g_cnt = sum(
            1
            for s in samples
            for c in s.get("retrieved_chunks", [])
            if c.get("in_context", True) and c.get("origin") == "graph"
        )
        c_mean = np.mean([sum(len(t) for t in s.get("retrieved_contexts", [])) for s in samples])
        vec_means.append(v_cnt / n)
        nbr_means.append(n_cnt / n)
        gr_means.append(g_cnt / n)
        char_k.append(c_mean / 1000.0)

    bar_w = 0.62
    vec_arr = np.array(vec_means)
    nbr_arr = np.array(nbr_means)
    gr_arr = np.array(gr_means)

    ax1.bar(
        positions,
        vec_arr,
        width=bar_w,
        color="#56B4E9",
        edgecolor="#222222",
        linewidth=0.6,
        label="Vektor (seed)",
        zorder=3,
    )
    ax1.bar(
        positions,
        nbr_arr,
        width=bar_w,
        bottom=vec_arr,
        color="#E69F00",
        edgecolor="#222222",
        linewidth=0.6,
        hatch="///",
        label="Neighbor (±1)",
        zorder=3,
    )
    ax1.bar(
        positions,
        gr_arr,
        width=bar_w,
        bottom=vec_arr + nbr_arr,
        color="#CC79A7",
        edgecolor="#222222",
        linewidth=0.6,
        hatch="...",
        label="Graf Neo4j",
        zorder=3,
    )

    for pos, tot, ck in zip(positions, vec_arr + nbr_arr + gr_arr, char_k, strict=True):
        ax1.text(
            pos,
            tot + 0.32,
            f"{fmt_id(tot, 1)}\n({fmt_id(ck, 1)}k)",
            ha="center",
            va="bottom",
            fontsize=5.9,
            color="#111111",
            linespacing=1.05,
        )

    ax1.axvline(2.24, color="#AAAAAA", linestyle=":", linewidth=0.9, zorder=1)
    ax1.axvline(5.08, color="#AAAAAA", linestyle=":", linewidth=0.9, zorder=1)
    ax1.set_title("(b) Komposisi Chunk & Panjang Konteks Akhir", pad=8)
    ax1.set_xticks(positions)
    ax1.set_xticklabels(["Sim", "RRF", "Rer"] * 3, fontsize=7.0)
    for center, lbl in [(0.82, "eval15"), (3.66, "eval10"), (6.50, "eval20")]:
        ax1.text(
            center,
            -0.13,
            lbl,
            transform=ax1.get_xaxis_transform(),
            ha="center",
            va="top",
            fontsize=7.6,
            fontweight="bold",
        )
    ax1.set_xlim(-0.55, 7.87)
    ax1.set_ylim(0.0, 15.6)
    ax1.set_yticks([0, 3, 6, 9, 12, 15])
    ax1.set_ylabel("Rerata Chunk / Pertanyaan")
    ax1.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.22),
        ncol=3,
        frameon=False,
        columnspacing=0.9,
        handlelength=1.4,
        fontsize=7.4,
    )

    out_pdf = FIGURES_DIR / "evaluasi-retrieval-bab5.pdf"
    fig.savefig(out_pdf, format="pdf", dpi=300)
    if preview_dir is not None:
        fig.savefig(preview_dir / "evaluasi-retrieval-bab5.png", format="png", dpi=300)
    plt.close(fig)


def make_figure_strategy(
    final_data: dict[str, dict[str, dict]],
    preview_dir: Path | None = None,
) -> None:
    """Figure 2 (Subbab 5.9.4): Pooled 4-metric comparison (N=45) & FC per dataset."""
    fig, axes = plt.subplots(
        1,
        2,
        figsize=(TEXT_WIDTH_IN, 3.00),
        gridspec_kw={"width_ratios": [1.22, 1.0]},
        sharey=True,
        layout="constrained",
    )

    # --- Panel (a): Pooled 4 metrics across all 45 questions ---
    ax0 = axes[0]
    ax0.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
    ax0.set_axisbelow(True)

    metrics = [
        ("passage_recall", "Passage\nRecall"),
        ("context_recall", "Context\nRecall"),
        ("faithfulness", "Faithful-\nness"),
        ("factual_correctness(mode=f1)", "Factual\nCorr. (F1)"),
    ]
    x0 = np.arange(len(metrics))
    width = 0.25

    for idx, strat in enumerate(STRATEGIES):
        offset = (idx - 1) * width
        means = [pooled_metric_mean(final_data, strat, mk) for mk, _ in metrics]
        bars = ax0.bar(
            x0 + offset,
            means,
            width=width * 0.90,
            color=STRAT_COLORS[strat],
            edgecolor="#222222",
            linewidth=0.6,
            hatch=STRAT_HATCHES[strat],
            label=STRAT_LABELS[strat],
            zorder=3,
        )
        for bar, val in zip(bars, means, strict=True):
            ax0.text(
                bar.get_x() + bar.get_width() / 2.0,
                val + 0.022,
                fmt_id(val, 2),
                ha="center",
                va="bottom",
                fontsize=6.6,
                color="#111111",
            )

    ax0.set_title("(a) Rerata 4 Metrik Gabungan (N = 45)", pad=8)
    ax0.set_xticks(x0)
    ax0.set_xticklabels([lbl for _, lbl in metrics], fontsize=7.6)
    ax0.set_ylim(0.0, 1.15)
    ax0.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax0.set_yticklabels([fmt_id(v, 1) for v in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
    ax0.set_ylabel("Skor Rata-Rata (0–1)")

    # --- Panel (b): Factual Correctness (F1) per dataset ---
    ax1 = axes[1]
    ax1.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
    ax1.set_axisbelow(True)

    x1 = np.arange(len(DATASETS))
    width1 = 0.25

    for idx, strat in enumerate(STRATEGIES):
        offset = (idx - 1) * width1
        means = [
            final_data[ds][strat]["aggregate"]["metrics"]["factual_correctness(mode=f1)"]["mean"]
            for ds in DATASETS
        ]
        bars = ax1.bar(
            x1 + offset,
            means,
            width=width1 * 0.90,
            color=STRAT_COLORS[strat],
            edgecolor="#222222",
            linewidth=0.6,
            hatch=STRAT_HATCHES[strat],
            label=STRAT_LABELS[strat],
            zorder=3,
        )
        for bar, val in zip(bars, means, strict=True):
            ax1.text(
                bar.get_x() + bar.get_width() / 2.0,
                val + 0.022,
                fmt_id(val, 2),
                ha="center",
                va="bottom",
                fontsize=7.0,
                color="#111111",
            )

    ax1.set_title("(b) Factual Correctness (F1) per Dataset", pad=8)
    ax1.set_xticks(x1)
    ax1.set_xticklabels([DATASET_LABELS[ds] for ds in DATASETS], fontsize=7.6)

    handles, labels = ax0.get_legend_handles_labels()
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


def make_figure_evolution_distribution(
    prior_data: dict[str, dict[str, dict]],
    final_data: dict[str, dict[str, dict]],
    preview_dir: Path | None = None,
) -> None:
    """Figure 3 (Subbab 5.9.4): (a) Pre->Post revision slope (N=45); (b) FC distribution."""
    fig, axes = plt.subplots(
        1,
        2,
        figsize=(TEXT_WIDTH_IN, 3.20),
        gridspec_kw={"width_ratios": [0.92, 1.35]},
        layout="constrained",
    )

    # --- Panel (a): Connected slope plot 17-18 Des -> 22-23 Des (pooled N=45) ---
    ax0 = axes[0]
    ax0.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
    ax0.set_axisbelow(True)

    x_pos = np.array([0.0, 1.0])
    fc_pairs = {}
    for strat in STRATEGIES:
        fc_old = pooled_metric_mean(prior_data, strat, "factual_correctness(mode=f1)")
        fc_new = pooled_metric_mean(final_data, strat, "factual_correctness(mode=f1)")
        fc_pairs[strat] = (fc_old, fc_new)
        ax0.plot(
            x_pos,
            [fc_old, fc_new],
            color=STRAT_COLORS[strat],
            marker=STRAT_MARKERS[strat],
            markersize=5.2,
            linewidth=1.6,
            linestyle="-",
            label=STRAT_LABELS[strat],
            zorder=4,
        )
        fth_old = pooled_metric_mean(prior_data, strat, "faithfulness")
        fth_new = pooled_metric_mean(final_data, strat, "faithfulness")
        ax0.plot(
            x_pos,
            [fth_old, fth_new],
            color=STRAT_COLORS[strat],
            marker=STRAT_MARKERS[strat],
            markersize=4.8,
            markerfacecolor="white",
            markeredgewidth=1.2,
            linewidth=1.15,
            linestyle="--",
            zorder=3,
        )

    # Spaced right-side annotations for FC deltas
    fc_y_targets = {"similarity": 0.840, "rrf": 0.798, "reranker": 0.754}
    for strat in STRATEGIES:
        fc_old, fc_new = fc_pairs[strat]
        delta = fc_new - fc_old
        ax0.text(
            1.05,
            fc_y_targets[strat],
            f"{fmt_id(fc_new, 2)} (+{fmt_id(delta, 2)})",
            va="center",
            ha="left",
            fontsize=6.8,
            color=STRAT_COLORS[strat],
            fontweight="bold",
        )

    ax0.text(0.5, 1.005, "Faithfulness (garis putus)", ha="center", va="bottom", fontsize=7.0, color="#333333")
    ax0.text(0.5, 0.640, "Factual Correctness F1 (penuh)", ha="center", va="top", fontsize=7.0, color="#333333")

    ax0.set_title("(a) Evolusi Skor Gabungan (N = 45)", pad=8)
    ax0.set_xlim(-0.18, 1.62)
    ax0.set_xticks([0.0, 1.0])
    ax0.set_xticklabels(["17–18 Des\n(sebelum)", "22–23 Des\n(sesudah)"])
    ax0.set_ylim(0.58, 1.06)
    ax0.set_yticks([0.6, 0.7, 0.8, 0.9, 1.0])
    ax0.set_yticklabels([fmt_id(v, 1) for v in [0.6, 0.7, 0.8, 0.9, 1.0]])
    ax0.set_ylabel("Skor Rata-Rata (0,6–1,0)")

    # --- Panel (b): Boxplot + raw observations of Factual Correctness (F1) ---
    ax1 = axes[1]
    ax1.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
    ax1.set_axisbelow(True)

    rng = np.random.default_rng(20261223)
    positions = [0.0, 0.78, 1.56, 2.74, 3.52, 4.30, 5.48, 6.26, 7.04]
    groups = [(ds, st) for ds in DATASETS for st in STRATEGIES]

    for pos, (ds, strat) in zip(positions, groups, strict=True):
        vals = [
            s["scores"]["factual_correctness(mode=f1)"]
            for s in final_data[ds][strat]["samples"]
            if isinstance(s.get("scores", {}).get("factual_correctness(mode=f1)"), (int, float))
        ]
        ax1.boxplot(
            [vals],
            positions=[pos],
            widths=0.46,
            patch_artist=True,
            showfliers=False,
            whis=(0, 100),  # Full min-max whiskers matching Table reporting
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
        jitter = rng.uniform(-0.13, 0.13, size=len(vals))
        ax1.scatter(
            np.full(len(vals), pos) + jitter,
            vals,
            color=STRAT_COLORS[strat],
            marker=STRAT_MARKERS[strat],
            s=11,
            alpha=0.72,
            edgecolors="white",
            linewidths=0.35,
            zorder=3,
        )
        mean_val = float(np.mean(vals))
        ax1.scatter(
            [pos],
            [mean_val],
            color="#111111",
            marker="D",
            s=20,
            edgecolors="white",
            linewidths=0.5,
            zorder=5,
        )

    ax1.axvline(2.15, color="#AAAAAA", linestyle=":", linewidth=0.9, zorder=1)
    ax1.axvline(4.89, color="#AAAAAA", linestyle=":", linewidth=0.9, zorder=1)
    ax1.set_title("(b) Sebaran Factual Correctness (F1) Putaran Akhir", pad=8)
    ax1.set_xticks([0.78, 3.52, 6.26])
    ax1.set_xticklabels(["eval15 (N=15)", "eval10 (N=10)", "eval20 (N=20)"], fontsize=7.6)
    ax1.set_xlim(-0.55, 7.59)
    ax1.set_ylim(0.0, 1.08)
    ax1.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax1.set_yticklabels([fmt_id(v, 1) for v in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
    ax1.set_ylabel("Factual Correctness (F1)")

    handles = [
        mpl.lines.Line2D(
            [0],
            [0],
            color=STRAT_COLORS[s],
            marker=STRAT_MARKERS[s],
            linewidth=1.5,
            markersize=5,
            label=STRAT_LABELS[s],
        )
        for s in STRATEGIES
    ]
    handles.append(
        mpl.lines.Line2D(
            [0],
            [0],
            color="none",
            marker="D",
            markerfacecolor="#111111",
            markeredgecolor="white",
            markersize=5.5,
            label="Rerata",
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


def pooled_mt_metric_mean(
    mt_data: dict[str, dict[str, dict]],
    strat: str,
    metric: str,
    *,
    level: str = "turn_macro",
) -> float:
    vals = []
    for ds in MT_DATASETS:
        for conv in mt_data[ds][strat]["conversations"]:
            source = conv.get("scores", {}) if level == "conversation" else conv.get("turn_scores_macro", {})
            val = source.get(metric)
            if isinstance(val, (int, float)):
                vals.append(float(val))
    return float(np.mean(vals))


def make_figure_multiturn(
    mt_data: dict[str, dict[str, dict]],
    preview_dir: Path | None = None,
) -> None:
    """Figure 4 (Subbab 5.9.5): (a) Agent Goal Accuracy per dataset; (b) 5 pooled MT metrics."""
    fig, axes = plt.subplots(
        1,
        2,
        figsize=(TEXT_WIDTH_IN, 3.05),
        gridspec_kw={"width_ratios": [0.95, 1.32]},
        sharey=True,
        layout="constrained",
    )

    # --- Panel (a): Agent Goal Accuracy per multi-turn dataset + pooled ---
    ax0 = axes[0]
    ax0.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
    ax0.set_axisbelow(True)

    groups_a = [
        ("mt_sample", "mt_sample\n(6)"),
        ("mt10_a", "mt10_a\n(10)"),
        ("mt10_b", "mt10_b\n(10)"),
        ("pooled", "Total\n(26)"),
    ]
    x0 = np.arange(len(groups_a))
    width0 = 0.275

    for idx, strat in enumerate(STRATEGIES):
        offset = (idx - 1) * width0
        vals = [
            pooled_mt_metric_mean(mt_data, strat, "agent_goal_accuracy", level="conversation")
            if key == "pooled"
            else mt_data[key][strat]["aggregate"]["conversation_metrics"]["agent_goal_accuracy"]["mean"]
            for key, _ in groups_a
        ]
        bars = ax0.bar(
            x0 + offset,
            vals,
            width=width0 * 0.86,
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
                fontsize=5.6,
                color="#111111",
            )

    ax0.axvline(2.5, color="#AAAAAA", linestyle=":", linewidth=0.9, zorder=1)
    ax0.set_title("(a) Agent Goal Accuracy per Dataset", pad=8)
    ax0.set_xticks(x0)
    ax0.set_xticklabels([lbl for _, lbl in groups_a], fontsize=7.3)
    ax0.set_ylim(0.0, 1.15)
    ax0.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax0.set_yticklabels([fmt_id(v, 1) for v in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
    ax0.set_ylabel("Skor Rata-Rata (0–1)")

    # --- Panel (b): Pooled 5 metrics across 26 conversations (macro + Topic Adherence) ---
    ax1 = axes[1]
    ax1.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.45, color="#888888", zorder=0)
    ax1.set_axisbelow(True)

    metrics_b = [
        ("passage_recall", "turn_macro", "Passage\nRecall"),
        ("context_recall", "turn_macro", "Context\nRecall"),
        ("faithfulness", "turn_macro", "Faithful-\nness"),
        ("factual_correctness(mode=f1)", "turn_macro", "Factual\nCorr. (F1)"),
        ("topic_adherence(mode=f1)", "conversation", "Topic\nAdh. (F1)"),
    ]
    x1 = np.arange(len(metrics_b))
    width1 = 0.265

    for idx, strat in enumerate(STRATEGIES):
        offset = (idx - 1) * width1
        means = [
            pooled_mt_metric_mean(mt_data, strat, mk, level=lvl)
            for mk, lvl, _ in metrics_b
        ]
        bars = ax1.bar(
            x1 + offset,
            means,
            width=width1 * 0.88,
            color=STRAT_COLORS[strat],
            edgecolor="#222222",
            linewidth=0.6,
            hatch=STRAT_HATCHES[strat],
            label=STRAT_LABELS[strat],
            zorder=3,
        )
        for bar, val in zip(bars, means, strict=True):
            ax1.text(
                bar.get_x() + bar.get_width() / 2.0,
                val + 0.022,
                fmt_id(val, 2),
                ha="center",
                va="bottom",
                fontsize=6.1,
                color="#111111",
            )

    ax1.axvline(3.5, color="#AAAAAA", linestyle=":", linewidth=0.9, zorder=1)
    ax1.set_title("(b) Rerata Metrik Multi-Turn Gabungan (26 Percakapan)", pad=8)
    ax1.set_xticks(x1)
    ax1.set_xticklabels([lbl for _, _, lbl in metrics_b], fontsize=7.4)

    handles, labels = ax0.get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="outside lower center",
        ncol=3,
        frameon=False,
        columnspacing=1.8,
        handlelength=2.0,
    )

    out_pdf = FIGURES_DIR / "evaluasi-multiturn-bab5.pdf"
    fig.savefig(out_pdf, format="pdf", dpi=300)
    if preview_dir is not None:
        fig.savefig(preview_dir / "evaluasi-multiturn-bab5.png", format="png", dpi=300)
    plt.close(fig)


def main() -> None:
    apply_style()
    prior_data = load_group(PRIOR_RUN_FILES)
    final_data = load_group(FINAL_RUN_FILES)
    mt_data = load_group(MT_RUN_FILES)
    preview_dir = Path(
        r"C:\Users\kusum\.gemini\antigravity\brain\24a20333-46f0-4952-ace0-0bf60d495417\scratch\fig_previews"
    )
    preview_dir.mkdir(parents=True, exist_ok=True)
    make_figure_retrieval(final_data, preview_dir=preview_dir)
    make_figure_strategy(final_data, preview_dir=preview_dir)
    make_figure_evolution_distribution(prior_data, final_data, preview_dir=preview_dir)
    make_figure_multiturn(mt_data, preview_dir=preview_dir)
    print("Generated vector PDFs in", FIGURES_DIR)


if __name__ == "__main__":
    main()
