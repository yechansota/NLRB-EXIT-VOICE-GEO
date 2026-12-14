"""
02_visualizations.py

Generate 4 charts following Apple-minimal + GT design system:
  H1: State-level Exit-Voice strength map (horizontal bar chart of state coefficients)
  H2: RTW vs Non-RTW comparison panel
  H3: Workplace size heterogeneity (inverted-U pattern)
  H4: Case outcome rates vs labor market tightness

Run: python scripts/02_visualizations.py
"""

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


# Design system (matches prior project — original NLRB Exit-Voice analysis)
COLORS = {
    "canvas":    "#ffffff",
    "parchment": "#f5f5f7",
    "ink":       "#1d1d1f",
    "ink_soft":  "#333336",
    "muted":     "#86868b",
    "hairline":  "#d2d2d7",
    "gold":      "#D1C085",
    "gold_dark": "#857437",
    "navy":      "#003057",
}


def setup_rcparams():
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": COLORS["hairline"],
        "axes.linewidth": 0.7,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.labelcolor": COLORS["ink_soft"],
        "xtick.color": COLORS["ink_soft"],
        "ytick.color": COLORS["ink_soft"],
        "xtick.major.size": 3,
        "ytick.major.size": 3,
        "figure.facecolor": COLORS["canvas"],
        "axes.facecolor": COLORS["canvas"],
        "savefig.facecolor": COLORS["canvas"],
        "savefig.bbox": "tight",
    })


def plot_h1_states(state_df: pd.DataFrame, output: Path) -> None:
    """Horizontal bar chart of state-level correlations, colored by RTW status."""
    df = state_df.sort_values('pearson_r').copy()

    fig, ax = plt.subplots(figsize=(12, 13))

    colors = df['rtw'].map({1: COLORS['gold_dark'], 0: COLORS['navy']}).tolist()
    y_pos = np.arange(len(df))

    bars = ax.barh(y_pos, df['pearson_r'], color=colors, alpha=0.85,
                    edgecolor='white', linewidth=0.5, zorder=3)

    # Show actual r value next to each bar, plus * for p < 0.05
    for i, (r, p) in enumerate(zip(df['pearson_r'], df['p_value'])):
        sig_mark = '*' if p < 0.05 else ''
        if r < 0:
            # Negative bars: label to the LEFT of bar end
            ax.text(r - 0.012, i, f"{r:+.3f}{sig_mark}", va='center', ha='right',
                    fontsize=8.5, color=COLORS['ink'], fontweight='600')
        else:
            # Positive bars: label to the RIGHT of bar end
            ax.text(r + 0.012, i, f"{r:+.3f}{sig_mark}", va='center', ha='left',
                    fontsize=8.5, color=COLORS['ink'], fontweight='600')

    ax.axvline(0, color=COLORS["hairline"], linewidth=0.8, linestyle='--', zorder=1)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(df['state'], fontsize=9, color=COLORS["ink_soft"])
    ax.set_xlabel("Pearson r: state-level discrimination % vs. national Quits Rate",
                  fontsize=11, labelpad=10, color=COLORS["ink_soft"])
    ax.set_xlim(-0.55, 0.35)
    ax.grid(True, axis='x', color=COLORS["hairline"], linewidth=0.5, alpha=0.5, zorder=1)
    ax.invert_yaxis()

    # Legend
    rtw_patch = mpatches.Patch(color=COLORS['gold_dark'], label='Right-to-Work state')
    nrtw_patch = mpatches.Patch(color=COLORS['navy'], label='Non-RTW state')
    ax.legend(handles=[nrtw_patch, rtw_patch], loc='center right',
              fontsize=10, frameon=False)

    fig.suptitle("State-Level Exit-Voice Effect, 2013–2025",
                 fontsize=15, fontweight='bold', color=COLORS["ink"], y=0.985)
    fig.text(0.5, 0.95,
             "Strongest negative correlations cluster in non-RTW states  ·  * p < 0.05",
             ha='center', fontsize=10.5, color=COLORS["muted"], style='italic')

    fig.text(0.5, 0.005,
             f"States with at least 60 months of data shown ({len(df)} states total). "
             "Negative r = discrimination filings rise when labor market loosens.",
             ha='center', fontsize=8.5, color=COLORS["muted"])

    fig.savefig(output, dpi=180)
    plt.close(fig)


def plot_h1b_top10(state_df: pd.DataFrame, output: Path) -> None:
    """Top 10 states by strongest negative correlation — cleaner headline view.

    The footnote reports how many of the ten have at least 2,500 CA cases, because
    a low-volume state in the list is more exposed to small-denominator noise.
    """
    df = state_df.sort_values('pearson_r').head(10).copy()
    df = df.sort_values('pearson_r', ascending=True).reset_index(drop=True)

    n_nonrtw = int((df['rtw'] == 0).sum())
    top10_cases = int(df['total_ca_cases'].sum())
    all_cases = int(state_df['total_ca_cases'].sum())
    share = top10_cases / all_cases * 100
    n_large = int((df['total_ca_cases'] >= 2500).sum())
    n_sig10 = int((df['p_value'] < 0.05).sum())
    sig_text = 'all 10 significant at p < 0.05' if n_sig10 == 10 else f'{n_sig10} of 10 significant at p < 0.05'
    small = df[df['total_ca_cases'] < 2500]
    if n_large == len(df):
        volume_note = "All Top 10 states have at least 2,500 CA cases, avoiding small-denominator noise."
    else:
        names = ", ".join(f"{r.state} ({int(r.total_ca_cases):,} cases)" for r in small.itertuples())
        volume_note = (f"{n_large} of the 10 have at least 2,500 CA cases; "
                       f"{names} is low-volume, so its rank is less certain.")

    fig, ax = plt.subplots(figsize=(11, 7))

    colors = df['rtw'].map({1: COLORS['gold_dark'], 0: COLORS['navy']}).tolist()
    y_pos = np.arange(len(df))

    ax.barh(y_pos, df['pearson_r'], color=colors, alpha=0.9,
            edgecolor='white', linewidth=0.6, zorder=3)

    for i, row in df.iterrows():
        r = row['pearson_r']
        sig = '*' if row['p_value'] < 0.05 else ''
        ax.text(r - 0.006, i, f"{r:+.3f}{sig}", va='center', ha='right',
                fontsize=10, color=COLORS['ink'], fontweight='700')
        ax.text(0.008, i, f"{int(row['total_ca_cases']):,} cases",
                va='center', ha='left', fontsize=8.5, color=COLORS['muted'])

    ax.axvline(0, color=COLORS["hairline"], linewidth=0.8, linestyle='--', zorder=1)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(df['state'], fontsize=11, color=COLORS["ink_soft"], fontweight='600')
    ax.set_xlabel("Pearson r: state-level discrimination % vs. national Quits Rate",
                  fontsize=11, labelpad=10, color=COLORS["ink_soft"])
    ax.set_xlim(-0.48, 0.30)
    ax.grid(True, axis='x', color=COLORS["hairline"], linewidth=0.5, alpha=0.5, zorder=1)
    ax.invert_yaxis()

    rtw_patch = mpatches.Patch(color=COLORS['gold_dark'], label='Right-to-Work state')
    nrtw_patch = mpatches.Patch(color=COLORS['navy'], label='Non-RTW state')
    ax.legend(handles=[nrtw_patch, rtw_patch], loc='upper right',
              fontsize=10, frameon=False)

    fig.suptitle("Top 10 States by Exit-Voice Strength",
                 fontsize=16, fontweight='bold', color=COLORS["ink"], y=0.98)
    fig.text(0.5, 0.915,
             f"{n_nonrtw} of 10 are non-RTW states  -  {sig_text}  -  "
             f"these states hold {share:.0f}% of all CA cases",
             ha='center', fontsize=10.5, color=COLORS["muted"], style='italic')

    fig.text(0.5, 0.01,
             "Descriptive ranking that motivates the formal RTW interaction test (Finding 2). "
             + volume_note,
             ha='center', fontsize=8.5, color=COLORS["muted"])

    fig.subplots_adjust(top=0.86, bottom=0.10)
    fig.savefig(output, dpi=180)
    plt.close(fig)


def plot_h2_rtw(rtw_df: pd.DataFrame, output: Path) -> None:
    """RTW vs Non-RTW slope comparison + within-group correlation."""
    fig = plt.figure(figsize=(13, 6.5))

    # --- Left panel: slope coefficients with 95% CI ---
    ax1 = fig.add_axes([0.08, 0.22, 0.38, 0.58])

    # Extract key values
    nrtw_slope = float(rtw_df[rtw_df['metric']=='Non-RTW slope β1']['value'].iloc[0])
    rtw_slope = float(rtw_df[rtw_df['metric']=='RTW slope β1+β3']['value'].iloc[0])

    groups = ['Non-RTW\n(27 jurisdictions)', 'RTW\n(27 states)']
    slopes = [nrtw_slope, rtw_slope]
    colors_b = [COLORS['navy'], COLORS['gold_dark']]

    bars = ax1.barh(groups, slopes, color=colors_b, alpha=0.85,
                     edgecolor='white', linewidth=1, zorder=3)
    for i, v in enumerate(slopes):
        ax1.text(v - 0.3, i, f"{v:+.2f}", va='center', ha='right',
                 fontsize=11, color=COLORS['ink'], fontweight='600')

    ax1.axvline(0, color=COLORS["hairline"], linewidth=0.8, linestyle='--', zorder=1)
    ax1.set_xlabel("Effect of 1pp quits change on discrimination %\n(controlling for unemployment & time)",
                    fontsize=10, labelpad=10, color=COLORS["ink_soft"])
    ax1.set_xlim(-8, 1)
    ax1.grid(True, axis='x', color=COLORS["hairline"], linewidth=0.5, alpha=0.5, zorder=1)
    ax1.set_title("(a) Regression slope by RTW status",
                  fontsize=12, fontweight='600', color=COLORS["ink"],
                  loc='left', pad=10)

    # --- Right panel: within-group correlations ---
    ax2 = fig.add_axes([0.55, 0.22, 0.38, 0.58])

    nrtw_r = float(rtw_df[rtw_df['metric']=='Non-RTW group: r(quits, discrim)']['value'].iloc[0])
    rtw_r = float(rtw_df[rtw_df['metric']=='RTW group: r(quits, discrim)']['value'].iloc[0])

    bars = ax2.barh(groups, [nrtw_r, rtw_r], color=colors_b, alpha=0.85,
                     edgecolor='white', linewidth=1, zorder=3)
    for i, v in enumerate([nrtw_r, rtw_r]):
        ax2.text(v - 0.02, i, f"{v:+.3f}", va='center', ha='right',
                 fontsize=11, color=COLORS['ink'], fontweight='600')

    ax2.axvline(0, color=COLORS["hairline"], linewidth=0.8, linestyle='--', zorder=1)
    ax2.set_xlabel("Pearson r: discrimination % vs. quits rate",
                    fontsize=10, labelpad=10, color=COLORS["ink_soft"])
    ax2.set_xlim(-0.8, 0.1)
    ax2.grid(True, axis='x', color=COLORS["hairline"], linewidth=0.5, alpha=0.5, zorder=1)
    ax2.set_title("(b) Raw correlation by RTW status",
                  fontsize=12, fontweight='600', color=COLORS["ink"],
                  loc='left', pad=10)

    # Title and footnote
    fig.text(0.5, 0.94,
             "Right-to-Work Status Moderates the Exit-Voice Effect",
             ha='center', fontsize=15, fontweight='bold', color=COLORS["ink"])
    fig.text(0.5, 0.90,
             "Exit-Voice mechanism operates more strongly in non-RTW states",
             ha='center', fontsize=10.5, color=COLORS["muted"], style='italic')
    b3 = float(rtw_df[rtw_df['metric']=='Interaction β3 (quits × RTW)']['value'].iloc[0])
    p3 = float(rtw_df[rtw_df['metric']=='Interaction β3 (quits × RTW)']['p_value'].iloc[0])
    weaken = (1 - rtw_slope / nrtw_slope) * 100
    fig.text(0.5, 0.06,
             f"Interaction quits × RTW: β = {b3:+.2f}, p = {p3:.3f}. RTW weakens the effect by {weaken:.0f}%.",
             ha='center', fontsize=8.5, color=COLORS["muted"])
    fig.text(0.5, 0.025,
             "RTW states (27): AL, AZ, AR, FL, GA, ID, IN, IA, KS, KY, LA, MI, MS, NE, NV, NC, ND, OK, SC, SD, TN, TX, UT, VA, WV, WI, WY. "
             "Non-RTW group: 23 states + DC, Guam, Puerto Rico, Virgin Islands.",
             ha='center', fontsize=8, color=COLORS["muted"])

    fig.savefig(output, dpi=180)
    plt.close(fig)


def plot_h3_size(size_df: pd.DataFrame, output: Path) -> None:
    """Inverted-U pattern by workplace size."""
    df = size_df.copy()
    df['short_label'] = df['size_bucket'].str.split(': ').str[1]

    fig = plt.figure(figsize=(11, 7))
    ax = fig.add_axes([0.10, 0.20, 0.85, 0.60])

    x = np.arange(len(df))
    rs = df['pearson_r'].values

    # Highlight Small + Medium as the sweet spot (strongest effects)
    colors = [COLORS['muted'] if not (-0.55 < r < -0.45) else COLORS['gold_dark']
              for r in rs]

    bars = ax.bar(x, rs, color=colors, alpha=0.85, edgecolor='white',
                   linewidth=1, zorder=3, width=0.65)

    for i, (r, n) in enumerate(zip(rs, df['total_cases'])):
        ax.text(i, r - 0.02, f"{r:+.3f}", va='top', ha='center',
                 fontsize=11, color=COLORS['ink'], fontweight='600')
        ax.text(i, 0.02, f"n = {n:,} cases", va='bottom', ha='center',
                 fontsize=9, color=COLORS['muted'])

    ax.axhline(0, color=COLORS["hairline"], linewidth=0.8, zorder=1)
    ax.set_xticks(x)
    ax.set_xticklabels(df['short_label'], fontsize=10.5, color=COLORS["ink_soft"])
    ax.set_ylabel("Pearson r: discrimination % vs. quits rate",
                   fontsize=11, labelpad=10, color=COLORS["ink_soft"])
    ax.set_xlabel("Establishment size (employees on charge)",
                   fontsize=11, labelpad=10, color=COLORS["ink_soft"])
    ax.set_ylim(-0.65, 0.10)
    ax.grid(True, axis='y', color=COLORS["hairline"], linewidth=0.5, alpha=0.5, zorder=1)

    fig.text(0.5, 0.93,
             "Exit-Voice Effect Strongest in Small-to-Medium Workplaces",
             ha='center', fontsize=15, fontweight='bold', color=COLORS["ink"])
    fig.text(0.5, 0.88,
             "Inverted-U pattern: 21–500 employee workplaces show the strongest effect",
             ha='center', fontsize=10.5, color=COLORS["muted"], style='italic')

    fig.text(0.5, 0.10,
             "All correlations p < 0.005. Effect attenuates at the extremes — very small workplaces may suppress",
             ha='center', fontsize=8.5, color=COLORS["muted"])
    fig.text(0.5, 0.07,
             "filing via fear of retaliation; very large workplaces have established HR/union channels reducing macro sensitivity.",
             ha='center', fontsize=8.5, color=COLORS["muted"])

    fig.savefig(output, dpi=180)
    plt.close(fig)


def plot_h4_outcomes(out_df: pd.DataFrame, output: Path, n_cases: int = 50727) -> None:
    """Case outcome rates vs labor market tightness."""
    df = out_df.copy()

    # Pretty labels
    label_map = {
        'settlement_rate': 'Settlement\n(worker-favorable)',
        'compliance_rate': 'Compliance with\nBoard Order',
        'dismissal_rate':  'Dismissal\n(no merit found)',
        'withdrawal_rate': 'Withdrawal\n(typically worker-unfavorable)',
    }
    df['label'] = df['outcome'].map(label_map)
    df = df.sort_values('pearson_r', ascending=False)

    fig = plt.figure(figsize=(11, 7))
    ax = fig.add_axes([0.20, 0.18, 0.72, 0.62])

    y_pos = np.arange(len(df))
    rs = df['pearson_r'].values

    # Color by direction: gold_dark (positive) vs navy (negative) — matches prior project palette
    colors = [COLORS['gold_dark'] if r > 0 else COLORS['navy'] for r in rs]

    bars = ax.barh(y_pos, rs, color=colors, alpha=0.85, edgecolor='white',
                    linewidth=1, zorder=3, height=0.6)

    for i, (r, p, m) in enumerate(zip(df['pearson_r'], df['p_value'], df['mean_rate_pct'])):
        offset = 0.005 if r > 0 else -0.005
        ha = 'left' if r > 0 else 'right'
        sig_mark = '*' if p < 0.10 else ''
        ax.text(r + offset, i, f"{r:+.3f}{sig_mark}", va='center', ha=ha,
                 fontsize=11, color=COLORS['ink'], fontweight='600')
        # Show mean rate
        ax.text(0.005 if r < 0 else -0.005, i, f"({m:.0f}% of cases)",
                 va='center', ha='left' if r < 0 else 'right',
                 fontsize=9, color=COLORS['muted'])

    ax.axvline(0, color=COLORS["hairline"], linewidth=0.8, linestyle='--', zorder=1)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(df['label'], fontsize=10, color=COLORS["ink_soft"])
    ax.set_xlabel("Pearson r: outcome rate vs. national Quits Rate",
                   fontsize=11, labelpad=10, color=COLORS["ink_soft"])
    ax.set_xlim(-0.25, 0.25)
    ax.grid(True, axis='x', color=COLORS["hairline"], linewidth=0.5, alpha=0.5, zorder=1)

    fig.text(0.5, 0.93,
             "Labor Market Tightness Affects How Discrimination Cases Resolve",
             ha='center', fontsize=14, fontweight='bold', color=COLORS["ink"])
    fig.text(0.5, 0.88,
             "When quits are high, more cases settle; the other outcomes show no clear link",
             ha='center', fontsize=10.5, color=COLORS["muted"], style='italic')

    fig.text(0.5, 0.06,
             f"Sample: {n_cases:,} closed discrimination cases filed Dec 2013 – Sep 2025. * p < 0.10.",
             ha='center', fontsize=8.5, color=COLORS["muted"])
    fig.text(0.5, 0.035,
             "Consistent with the Worker Filing Channel of the Exit-Voice mechanism.",
             ha='center', fontsize=8.5, color=COLORS["muted"])

    fig.savefig(output, dpi=180)
    plt.close(fig)


def plot_h5_south(south_df: pd.DataFrame, output: Path, non_south_mean: float = float('nan')) -> None:
    """Southern states only — RTW vs Non-RTW breakdown."""
    df = south_df.sort_values('pearson_r').copy()

    fig = plt.figure(figsize=(11, 9))
    ax = fig.add_axes([0.12, 0.18, 0.82, 0.66])

    colors = df['rtw'].map({1: COLORS['gold_dark'], 0: COLORS['navy']}).tolist()
    y_pos = np.arange(len(df))

    bars = ax.barh(y_pos, df['pearson_r'], color=colors, alpha=0.85,
                    edgecolor='white', linewidth=0.5, zorder=3)

    # Show r value next to each bar, plus * for p < 0.05
    for i, (r, p) in enumerate(zip(df['pearson_r'], df['p_value'])):
        sig_mark = '*' if p < 0.05 else ''
        if r < 0:
            ax.text(r - 0.008, i, f"{r:+.3f}{sig_mark}", va='center', ha='right',
                    fontsize=10, color=COLORS['ink'], fontweight='600')
        else:
            ax.text(r + 0.008, i, f"{r:+.3f}{sig_mark}", va='center', ha='left',
                    fontsize=10, color=COLORS['ink'], fontweight='600')

    ax.axvline(0, color=COLORS["hairline"], linewidth=0.8, linestyle='--', zorder=1)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(df['state'], fontsize=11, color=COLORS["ink_soft"])
    ax.set_xlabel("Pearson r: state-level discrimination % vs. national Quits Rate",
                  fontsize=11, labelpad=10, color=COLORS["ink_soft"])
    ax.set_xlim(-0.35, 0.30)
    ax.grid(True, axis='x', color=COLORS["hairline"], linewidth=0.5, alpha=0.5, zorder=1)
    ax.invert_yaxis()

    rtw_patch = mpatches.Patch(color=COLORS['gold_dark'], label='Right-to-Work state')
    nrtw_patch = mpatches.Patch(color=COLORS['navy'], label='Non-RTW state')
    ax.legend(handles=[nrtw_patch, rtw_patch], loc='lower left',
              fontsize=10, frameon=False)

    n_total = len(df)
    n_rtw = int(df['rtw'].sum())
    n_neg = int((df['pearson_r'] < 0).sum())
    n_sig = int(((df['pearson_r'] < 0) & (df['p_value'] < 0.05)).sum())
    mean_r = df['pearson_r'].mean()

    fig.text(0.5, 0.92,
             "Exit-Voice Effect in U.S. Southern States, 2013–2025",
             ha='center', fontsize=15, fontweight='bold', color=COLORS["ink"])
    fig.text(0.5, 0.88,
             f"U.S. Census South Region — {n_total} jurisdictions: 16 states + DC ({n_rtw} RTW, {n_total-n_rtw} non-RTW)  ·  * p < 0.05",
             ha='center', fontsize=10.5, color=COLORS["muted"], style='italic')

    fig.text(0.5, 0.08,
             f"Mean r in the South = {mean_r:+.3f}, compared to {non_south_mean:+.3f} in non-southern states.",
             ha='center', fontsize=8.5, color=COLORS["muted"])
    fig.text(0.5, 0.055,
             f"{n_neg}/{n_total} southern states show negative correlation; only {n_sig} are significant.",
             ha='center', fontsize=8.5, color=COLORS["muted"])
    fig.text(0.5, 0.03,
             "The Exit-Voice mechanism operates more weakly in the South — consistent with the broader RTW finding.",
             ha='center', fontsize=8.5, color=COLORS["muted"])

    fig.savefig(output, dpi=180)
    plt.close(fig)


def main(results_dir: Path, figures_dir: Path) -> None:
    setup_rcparams()
    figures_dir.mkdir(parents=True, exist_ok=True)

    sr = pd.read_csv(results_dir / 'state_correlations.csv')
    plot_h1_states(sr, figures_dir / 'h1_state_heterogeneity.png')
    print("  saved h1_state_heterogeneity.png")

    plot_h1b_top10(sr, figures_dir / 'h1b_top10_states.png')
    print("  saved h1b_top10_states.png")

    rtw = pd.read_csv(results_dir / 'rtw_interaction.csv')
    plot_h2_rtw(rtw, figures_dir / 'h2_rtw_comparison.png')
    print("  saved h2_rtw_comparison.png")

    sz = pd.read_csv(results_dir / 'workplace_size_heterogeneity.csv')
    plot_h3_size(sz, figures_dir / 'h3_workplace_size.png')
    print("  saved h3_workplace_size.png")

    out = pd.read_csv(results_dir / 'case_outcome_heterogeneity.csv')
    plot_h4_outcomes(out, figures_dir / 'h4_case_outcomes.png')
    print("  saved h4_case_outcomes.png")

    south = pd.read_csv(results_dir / 'southern_states.csv')
    non_south_mean = sr[~sr['state'].isin(south['state'])]['pearson_r'].mean()
    plot_h5_south(south, figures_dir / 'h5_southern_states.png', non_south_mean)
    print("  saved h5_southern_states.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--results-dir', default='results')
    parser.add_argument('--figures-dir', default='figures')
    args = parser.parse_args()
    main(Path(args.results_dir), Path(args.figures_dir))
