"""
01_geo_analysis.py

Heterogeneity analyses of the Exit-Voice relationship:
  Analysis 1: State-level — which states show strongest effect?
  Analysis 2: RTW vs Non-RTW — does state labor policy moderate the effect?
  Analysis 3: Workplace size — does establishment size matter?
  Analysis 4: Case outcome — does labor tightness affect how cases resolve?
              (plus a timing robustness check)
  Analysis 5: Southern states (U.S. Census South Region)

Input:  data/raw/combined_panel.csv.gz   (NLRB cases)
        data/raw/JTSQUR.csv              (FRED quits rate)
        data/raw/UNRATE.csv              (FRED unemployment)

Output: data/processed/state_month_panel.csv
        results/state_correlations.csv
        results/rtw_interaction.csv
        results/workplace_size_heterogeneity.csv
        results/case_outcome_heterogeneity.csv
        results/case_outcome_timing_robustness.csv
        results/southern_states.csv

Run:    python 01_geo_analysis.py --data-dir data --results-dir results
"""

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm


# 27 states treated as RTW: the 26 current RTW states plus Michigan, which was RTW from March 2013
# to February 2024 (repeal signed March 2023). We use each state's dominant status during 2013-2025.
RTW_STATES = {
    'AL', 'AZ', 'AR', 'FL', 'GA', 'ID', 'IN', 'IA', 'KS', 'KY',
    'LA', 'MI', 'MS', 'NE', 'NV', 'NC', 'ND', 'OK', 'SC', 'SD',
    'TN', 'TX', 'UT', 'VA', 'WV', 'WI', 'WY'
}

DISCRIM_PATTERN = (
    r"8\(a\)\(3\)\s+(?:Discharge|Discipline|Changes|Refusal to Reinstate|Lockout)"
)


def build_state_month_panel(nlrb_path: Path, output_path: Path) -> pd.DataFrame:
    nlrb = pd.read_csv(nlrb_path, low_memory=False, parse_dates=['Date Filed'])
    nlrb['ym'] = nlrb['Date Filed'].dt.to_period('M').dt.to_timestamp()
    nlrb['rtw'] = nlrb['state'].isin(RTW_STATES).astype(int)

    ca = nlrb[nlrb['case_subtype'] == 'CA'].copy()
    ca['is_discrim'] = ca['Allegations'].str.contains(DISCRIM_PATTERN, regex=True, na=False).astype(int)

    panel = ca.groupby(['state', 'ym']).agg(
        ca_count=('Case Number', 'count'),
        n_discrimination=('is_discrim', 'sum'),
        rtw=('rtw', 'first'),
    ).reset_index()
    panel['pct_discrimination'] = (panel['n_discrimination'] / panel['ca_count']) * 100

    output_path.parent.mkdir(parents=True, exist_ok=True)
    panel.to_csv(output_path, index=False)
    return panel


def analysis_1_state_correlations(panel: pd.DataFrame, quits: pd.DataFrame,
                                    output_path: Path) -> pd.DataFrame:
    """State-level Exit-Voice correlation strength."""
    merged = panel.merge(quits, left_on='ym', right_on='date', how='left').dropna(subset=['quits_rate'])

    rows = []
    for state in merged['state'].unique():
        sub = merged[merged['state'] == state]
        valid = sub.dropna(subset=['quits_rate', 'pct_discrimination'])
        if len(valid) < 60:
            continue
        r, p = stats.pearsonr(valid['quits_rate'], valid['pct_discrimination'])
        rows.append({
            'state': state,
            'n_months': len(valid),
            'total_ca_cases': int(sub['ca_count'].sum()),
            'mean_discrimination_pct': round(sub['pct_discrimination'].mean(), 2),
            'pearson_r': round(r, 3),
            'p_value': round(p, 5),
            'rtw': int(sub['rtw'].iloc[0]),
        })

    df = pd.DataFrame(rows).sort_values('pearson_r').reset_index(drop=True)
    df.to_csv(output_path, index=False)
    return df


def analysis_2_rtw_interaction(panel: pd.DataFrame, quits: pd.DataFrame,
                                 unrate: pd.DataFrame, output_path: Path) -> pd.DataFrame:
    """RTW interaction effect."""
    merged = (panel.merge(quits, left_on='ym', right_on='date', how='left')
                    .merge(unrate, left_on='ym', right_on='date', how='left', suffixes=('', '_u')))
    merged = merged.dropna(subset=['quits_rate'])
    merged['rtw_label'] = merged['rtw'].map({1: 'RTW', 0: 'Non-RTW'})

    # Aggregate by RTW group × month (volume-weighted)
    agg = merged.groupby(['ym', 'rtw_label']).agg(
        ca_count=('ca_count', 'sum'),
        n_discrim=('n_discrimination', 'sum'),
        quits_rate=('quits_rate', 'first'),
        unrate=('unrate', 'first'),
    ).reset_index()
    agg['pct_discrim'] = (agg['n_discrim'] / agg['ca_count']) * 100

    # Interaction regression with HAC SE
    df = agg.copy()
    df['rtw_dummy'] = (df['rtw_label'] == 'RTW').astype(int)
    df['quits_x_rtw'] = df['quits_rate'] * df['rtw_dummy']
    df['t'] = (df['ym'] - df['ym'].min()).dt.days / 30
    df = df.dropna(subset=['quits_rate', 'unrate', 'pct_discrim'])

    X = sm.add_constant(df[['quits_rate', 'rtw_dummy', 'quits_x_rtw', 'unrate', 't']])
    fit = sm.OLS(df['pct_discrim'], X).fit(cov_type='HAC', cov_kwds={'maxlags': 6})

    b1 = fit.params['quits_rate']
    b3 = fit.params['quits_x_rtw']

    # Group correlations
    rtw_r, rtw_p = stats.pearsonr(agg[agg['rtw_label']=='RTW']['quits_rate'],
                                    agg[agg['rtw_label']=='RTW']['pct_discrim'])
    nrtw_r, nrtw_p = stats.pearsonr(agg[agg['rtw_label']=='Non-RTW']['quits_rate'],
                                      agg[agg['rtw_label']=='Non-RTW']['pct_discrim'])

    out = pd.DataFrame([
        {'metric': 'RTW group: r(quits, discrim)', 'value': round(rtw_r, 3), 'p_value': round(rtw_p, 5)},
        {'metric': 'Non-RTW group: r(quits, discrim)', 'value': round(nrtw_r, 3), 'p_value': round(nrtw_p, 5)},
        {'metric': 'Non-RTW slope β1', 'value': round(b1, 3), 'p_value': round(fit.pvalues['quits_rate'], 5)},
        {'metric': 'RTW slope β1+β3', 'value': round(b1 + b3, 3), 'p_value': None},
        {'metric': 'Interaction β3 (quits × RTW)', 'value': round(b3, 3), 'p_value': round(fit.pvalues['quits_x_rtw'], 5)},
        {'metric': 'RTW main effect β2', 'value': round(fit.params['rtw_dummy'], 3), 'p_value': round(fit.pvalues['rtw_dummy'], 5)},
        {'metric': 'unrate β', 'value': round(fit.params['unrate'], 3), 'p_value': round(fit.pvalues['unrate'], 5)},
        {'metric': 'time trend β', 'value': round(fit.params['t'], 3), 'p_value': round(fit.pvalues['t'], 5)},
        {'metric': 'R-squared', 'value': round(fit.rsquared, 3), 'p_value': None},
        {'metric': 'N (group-months)', 'value': len(df), 'p_value': None},
    ])
    out.to_csv(output_path, index=False)
    return out


def analysis_3_workplace_size(nlrb_path: Path, quits: pd.DataFrame,
                                output_path: Path) -> pd.DataFrame:
    """Workplace size heterogeneity."""
    nlrb = pd.read_csv(nlrb_path, low_memory=False, parse_dates=['Date Filed'])
    ca = nlrb[nlrb['case_subtype'] == 'CA'].copy()
    ca['ym'] = ca['Date Filed'].dt.to_period('M').dt.to_timestamp()
    ca['is_discrim'] = ca['Allegations'].str.contains(DISCRIM_PATTERN, regex=True, na=False).astype(int)
    ca['size'] = ca['Employees on charge/petition']
    ca = ca[(ca['size'] >= 1) & (ca['size'] <= 500000)].copy()

    def size_bucket(n):
        if n <= 20: return '1: Micro (<=20)'
        elif n <= 100: return '2: Small (21-100)'
        elif n <= 500: return '3: Medium (101-500)'
        elif n <= 2000: return '4: Large (501-2000)'
        else: return '5: Very Large (>2000)'

    ca['size_bucket'] = ca['size'].apply(size_bucket)

    rows = []
    for bucket in sorted(ca['size_bucket'].unique()):
        sub = ca[ca['size_bucket'] == bucket]
        monthly = sub.groupby('ym').agg(
            ca_count=('Case Number', 'count'),
            n_discrim=('is_discrim', 'sum'),
        ).reset_index()
        monthly['pct_discrim'] = monthly['n_discrim'] / monthly['ca_count'] * 100
        monthly = monthly.merge(quits, left_on='ym', right_on='date', how='left').dropna(subset=['quits_rate'])
        if len(monthly) < 30:
            continue
        r, p = stats.pearsonr(monthly['quits_rate'], monthly['pct_discrim'])
        rows.append({
            'size_bucket': bucket,
            'total_cases': len(sub),
            'mean_pct_discrim': round(monthly['pct_discrim'].mean(), 2),
            'n_months': len(monthly),
            'pearson_r': round(r, 3),
            'p_value': round(p, 5),
        })

    df = pd.DataFrame(rows)
    df.to_csv(output_path, index=False)
    return df


def analysis_4_case_outcomes(nlrb_path: Path, quits: pd.DataFrame,
                              output_path: Path) -> pd.DataFrame:
    """How labor market affects case resolution outcomes."""
    nlrb = pd.read_csv(nlrb_path, low_memory=False, parse_dates=['Date Filed'])
    ca = nlrb[nlrb['case_subtype'] == 'CA'].copy()
    ca['ym'] = ca['Date Filed'].dt.to_period('M').dt.to_timestamp()
    ca['is_discrim'] = ca['Allegations'].str.contains(DISCRIM_PATTERN, regex=True, na=False).astype(int)

    disc = ca[(ca['is_discrim'] == 1) & (ca['Status'] == 'Closed')].copy()
    disc['is_settlement'] = disc['Reason Closed'].str.contains('Settlement', na=False).astype(int)
    disc['is_dismissal'] = disc['Reason Closed'].str.contains('Dismissal', na=False).astype(int)
    disc['is_withdrawal'] = disc['Reason Closed'].str.contains('Withdrawal', na=False).astype(int)
    disc['is_compliance'] = disc['Reason Closed'].str.contains('Compliance', na=False).astype(int)

    monthly = disc.groupby('ym').agg(
        total=('Case Number', 'count'),
        settlements=('is_settlement', 'sum'),
        dismissals=('is_dismissal', 'sum'),
        withdrawals=('is_withdrawal', 'sum'),
        compliance=('is_compliance', 'sum'),
    ).reset_index()
    monthly['settlement_rate'] = monthly['settlements'] / monthly['total'] * 100
    monthly['dismissal_rate'] = monthly['dismissals'] / monthly['total'] * 100
    monthly['withdrawal_rate'] = monthly['withdrawals'] / monthly['total'] * 100
    monthly['compliance_rate'] = monthly['compliance'] / monthly['total'] * 100
    monthly = monthly.merge(quits, left_on='ym', right_on='date', how='left').dropna(subset=['quits_rate'])

    rows = []
    for rate in ['settlement_rate', 'dismissal_rate', 'withdrawal_rate', 'compliance_rate']:
        r, p = stats.pearsonr(monthly['quits_rate'], monthly[rate])
        r2 = r ** 2
        # Cohen's convention for r as effect size: 0.1 small, 0.3 medium, 0.5 large
        if abs(r) < 0.1:
            effect = 'negligible'
        elif abs(r) < 0.3:
            effect = 'small'
        elif abs(r) < 0.5:
            effect = 'medium'
        else:
            effect = 'large'
        rows.append({
            'outcome': rate,
            'mean_rate_pct': round(monthly[rate].mean(), 2),
            'pearson_r': round(r, 3),
            'r_squared': round(r2, 3),
            'effect_size': effect,
            'p_value': round(p, 5),
            'n_months': len(monthly),
        })

    df = pd.DataFrame(rows)
    df.to_csv(output_path, index=False)
    return df


# U.S. Census Bureau South Region (16 states + DC)
SOUTHERN_STATES = {
    'AL', 'AR', 'DC', 'DE', 'FL', 'GA', 'KY', 'LA', 'MD', 'MS',
    'NC', 'OK', 'SC', 'TN', 'TX', 'VA', 'WV',
}


def analysis_case_outcome_timing(nlrb_path: Path, quits: pd.DataFrame,
                                  output_path: Path) -> pd.DataFrame:
    """
    Timing robustness check for case-outcome analysis. NLRB cases take time to
    resolve, so the labor market at filing differs from the labor market at closure.
    We re-run the outcome correlations under three timing specifications:
    quits rate at filing, at closure, and at the filing-closure midpoint.
    """
    nlrb = pd.read_csv(nlrb_path, low_memory=False, parse_dates=['Date Filed', 'Date Closed'])
    ca = nlrb[nlrb['case_subtype'] == 'CA'].copy()
    ca['is_discrim'] = ca['Allegations'].str.contains(DISCRIM_PATTERN, regex=True, na=False).astype(int)
    disc = ca[(ca['is_discrim'] == 1) & (ca['Status'] == 'Closed')].copy()
    disc = disc.dropna(subset=['Date Closed', 'Date Filed'])
    disc['lag_days'] = (disc['Date Closed'] - disc['Date Filed']).dt.days
    disc = disc[disc['lag_days'] >= 0]

    for col, pat in [('settlement', 'Settlement'), ('dismissal', 'Dismissal'),
                      ('withdrawal', 'Withdrawal')]:
        disc[f'is_{col}'] = disc['Reason Closed'].str.contains(pat, na=False).astype(int)

    disc['ym_filed'] = disc['Date Filed'].dt.to_period('M').dt.to_timestamp()
    disc['ym_closed'] = disc['Date Closed'].dt.to_period('M').dt.to_timestamp()
    disc['ym_mid'] = (disc['Date Filed'] +
                      (disc['Date Closed'] - disc['Date Filed']) / 2).dt.to_period('M').dt.to_timestamp()

    rows = []
    for timing_name, ym_col in [('At Filing', 'ym_filed'),
                                 ('At Closure', 'ym_closed'),
                                 ('At Midpoint', 'ym_mid')]:
        monthly = disc.groupby(ym_col).agg(
            total=('Case Number', 'count'),
            settlements=('is_settlement', 'sum'),
            dismissals=('is_dismissal', 'sum'),
            withdrawals=('is_withdrawal', 'sum'),
        ).reset_index()
        monthly.columns = ['ym', 'total', 'settlements', 'dismissals', 'withdrawals']
        monthly['settlement_rate'] = monthly['settlements'] / monthly['total'] * 100
        monthly['dismissal_rate'] = monthly['dismissals'] / monthly['total'] * 100
        monthly['withdrawal_rate'] = monthly['withdrawals'] / monthly['total'] * 100
        monthly = monthly.merge(quits, left_on='ym', right_on='date', how='left').dropna(subset=['quits_rate'])

        for rate in ['settlement_rate', 'dismissal_rate', 'withdrawal_rate']:
            r, p = stats.pearsonr(monthly['quits_rate'], monthly[rate])
            rows.append({
                'timing': timing_name,
                'outcome': rate,
                'pearson_r': round(r, 3),
                'p_value': round(p, 5),
                'n_months': len(monthly),
            })

    df = pd.DataFrame(rows)
    df.to_csv(output_path, index=False)
    return df


def analysis_southern_focus(state_corr_df: pd.DataFrame, output_path: Path) -> pd.DataFrame:
    """
    Subset state-level analysis to Southern states (U.S. Census South Region).
    Identifies which southern states show the Exit-Voice mechanism and
    how RTW status differentiates within the region.
    """
    df = state_corr_df.copy()
    df['southern'] = df['state'].isin(SOUTHERN_STATES).astype(int)
    south = df[df['southern'] == 1].copy().sort_values('pearson_r').reset_index(drop=True)
    south = south.drop(columns=['southern'])
    south.to_csv(output_path, index=False)
    return south


def main(data_dir: Path, results_dir: Path) -> None:
    print("=" * 70)
    print("HETEROGENEITY ANALYSIS — 4 dimensions of the Exit-Voice effect")
    print("=" * 70)

    # Load shared inputs
    quits = pd.read_csv(data_dir / 'raw' / 'JTSQUR.csv')
    quits.columns = ['date', 'quits_rate']
    quits['date'] = pd.to_datetime(quits['date'])

    unrate = pd.read_csv(data_dir / 'raw' / 'UNRATE.csv')
    unrate.columns = ['date', 'unrate']
    unrate['date'] = pd.to_datetime(unrate['date'])

    nlrb_path = data_dir / 'raw' / 'combined_panel.csv.gz'

    # Build state-month panel
    print("\n[Step 0] Building state-month panel...")
    panel = build_state_month_panel(nlrb_path, data_dir / 'processed' / 'state_month_panel.csv')
    print(f"  Saved state_month_panel.csv ({len(panel):,} rows, {panel['state'].nunique()} states)")

    # Analysis 1
    print("\n[Analysis 1] State-level correlations...")
    sr = analysis_1_state_correlations(panel, quits, results_dir / 'state_correlations.csv')
    neg = (sr['pearson_r'] < 0).sum()
    sig = ((sr['pearson_r'] < 0) & (sr['p_value'] < 0.05)).sum()
    print(f"  {len(sr)} states analyzed; {neg} show negative correlation; {sig} are significant")
    print(f"  Strongest negative: {sr.iloc[0]['state']} (r = {sr.iloc[0]['pearson_r']})")
    print(f"  Strongest positive: {sr.iloc[-1]['state']} (r = {sr.iloc[-1]['pearson_r']})")

    # Analysis 2
    print("\n[Analysis 2] RTW interaction...")
    rtw = analysis_2_rtw_interaction(panel, quits, unrate, results_dir / 'rtw_interaction.csv')
    print(rtw.to_string(index=False))

    # Analysis 3
    print("\n[Analysis 3] Workplace size heterogeneity...")
    sz = analysis_3_workplace_size(nlrb_path, quits, results_dir / 'workplace_size_heterogeneity.csv')
    print(sz.to_string(index=False))

    # Analysis 4
    print("\n[Analysis 4] Case outcome heterogeneity...")
    out = analysis_4_case_outcomes(nlrb_path, quits, results_dir / 'case_outcome_heterogeneity.csv')
    print(out.to_string(index=False))

    # Analysis 4b — timing robustness
    print("\n[Analysis 4b] Case outcome timing robustness...")
    tr = analysis_case_outcome_timing(nlrb_path, quits, results_dir / 'case_outcome_timing_robustness.csv')
    print(tr.to_string(index=False))

    # Analysis 5 — Southern states focus
    print("\n[Analysis 5] Southern states focus + RTW breakdown...")
    south = analysis_southern_focus(sr, results_dir / 'southern_states.csv')
    print(south.to_string(index=False))
    print(f"\n  Southern total: {len(south)} states. "
          f"Negative correlations: {(south['pearson_r']<0).sum()}, "
          f"significant: {((south['pearson_r']<0)&(south['p_value']<0.05)).sum()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--data-dir', default='data')
    parser.add_argument('--results-dir', default='results')
    args = parser.parse_args()
    main(Path(args.data_dir), Path(args.results_dir))
