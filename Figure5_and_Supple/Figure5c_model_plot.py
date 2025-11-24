#!/usr/bin/env python
# -*- coding: utf-8 -*-
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu, wilcoxon

PATH = 'C:/MetaRLProject/Code_HayatoMaeda/Proposed_model_1219/Decoding_model_1008.csv' 
MEASURES = ['choice', 'correct', 'outcome']
BOX_COLORS = [
    (58/255, 174/255,  73/255),  
    (226/255,   8/255, 129/255)  
]
YMIN, YMAX = 0.4, 1.01
Y_CHANCE = 0.5


def load_two_versions(path: str):
    df = pd.read_csv(path, encoding='utf-8')
    df_long = df.melt(var_name='var', value_name='value')

    parts = df_long['var'].str.split('_', expand=True)

    trial_map   = {'Rep': 'repeat',  'Alt': 'alternate'}
    measure_map = {'Cor': 'correct', 'Cho': 'choice', 'Out': 'outcome'}

    df_old = df_long.copy()
    df_old['trial']   = parts[0].map(trial_map)
    df_old['measure'] = parts[1].map(measure_map)
    df_old['version'] = 'old'

    df_new = df_long.copy()
    df_new['trial']   = parts[1].map(trial_map)
    df_new['measure'] = parts[2].map(measure_map)
    df_new['version'] = 'new'

    df_old = df_old.dropna(subset=['trial', 'measure', 'value'])
    df_new = df_new.dropna(subset=['trial', 'measure', 'value'])

    return df_old, df_new


def mannwhitney_by_version(df_old: pd.DataFrame, df_new: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for m in MEASURES:
        for ver, sub in [('old', df_old), ('new', df_new)]:
            a = sub[(sub.measure==m) & (sub.trial=='repeat')]['value']
            b = sub[(sub.measure==m) & (sub.trial=='alternate')]['value']
            if len(a) > 0 and len(b) > 0:
                u, p = mannwhitneyu(a, b, alternative='two-sided')
            else:
                u, p = float('nan'), float('nan')
            rows.append({'measure': m, 'version': ver, 'U': u, 'p-value': p})
    return pd.DataFrame(rows)


def wilcoxon_vs_chance(df_old: pd.DataFrame, df_new: pd.DataFrame, chance=0.5) -> pd.DataFrame:
    rows = []
    for m in MEASURES:
        for ver, sub in [('old', df_old), ('new', df_new)]:
            for t in ['repeat', 'alternate']:
                vals = sub[(sub.measure==m) & (sub.trial==t)]['value']
                if len(vals) > 0:
                    try:
                        stat, p = wilcoxon(vals - chance, zero_method='wilcox', alternative='two-sided')
                    except ValueError:
                        stat, p = float('nan'), float('nan')
                else:
                    stat, p = float('nan'), float('nan')
                rows.append({'measure': m, 'version': ver, 'trial': t, 'W': stat, 'p-value': f"{p:.2g}"})
    return pd.DataFrame(rows)


def plot_measures_oldnew(df_old: pd.DataFrame, df_new: pd.DataFrame):
    for m in MEASURES:
        sub_old = df_old[df_old.measure==m]
        sub_new = df_new[df_new.measure==m]

        rep_old = sub_old[sub_old.trial=='repeat']['value'].values
        alt_old = sub_old[sub_old.trial=='alternate']['value'].values
        rep_new = sub_new[sub_new.trial=='repeat']['value'].values
        alt_new = sub_new[sub_new.trial=='alternate']['value'].values

        data_plot = [rep_old, alt_old, rep_new, alt_new]
        positions = [1, 2, 4, 5]
        palette = [BOX_COLORS[0], BOX_COLORS[1], BOX_COLORS[0], BOX_COLORS[1]]

        fig, ax = plt.subplots(figsize=(4, 5))
        bp = ax.boxplot(
            data_plot,
            positions=positions,
            widths=0.6,
            patch_artist=True,
            showfliers=False
        )

        for i, box in enumerate(bp['boxes']):
            box.set_facecolor('none')
            box.set_edgecolor(palette[i])
            box.set_linewidth(0.8)

        for i in range(len(data_plot)):
            col = palette[i]
            bp['whiskers'][2*i].set(color=col, linewidth=0.8)
            bp['whiskers'][2*i+1].set(color=col, linewidth=0.8)
            bp['caps'][2*i].set(color=col, linewidth=0.8)
            bp['caps'][2*i+1].set(color=col, linewidth=0.8)
            bp['medians'][i].set(color=col, linewidth=0.8)
        rng = np.random.default_rng(0) 
        for pos, vals in zip(positions, data_plot):
            x_jitter = rng.uniform(-0.1, 0.1, size=len(vals))
            ax.scatter(np.full_like(vals, pos) + x_jitter,
                       vals,
                       color="black", s=10, alpha=0.7, zorder=3)

        ax.set_xticks([1.5, 4.5])
        ax.set_xticklabels(['old', 'new'])
        ax.set_xlabel('Version (each: repeat left, alternate right)')
        ax.set_ylabel('Value')
        ax.set_title(f'{m.capitalize()}: repeat vs alternate (old/new grouped)')
        ax.axhline(y=Y_CHANCE, linestyle='--', color='black')
        ax.set_ylim(YMIN, YMAX)
        ax.tick_params(axis='both', which='both', direction='in')

        ax.axvline(x=3, linestyle=':', linewidth=0.8, color='gray')

        plt.tight_layout()
        plt.show()


def main():
    df_old, df_new = load_two_versions(PATH)
    print('\n=== Mann–Whitney U tests (repeat vs alternate) ===')
    df_u = mannwhitney_by_version(df_old, df_new)
    print(df_u.to_string(index=False))

    print('\n=== Wilcoxon signed-rank tests vs 0.5 (two-sided) ===')
    df_ch = wilcoxon_vs_chance(df_old, df_new, chance=Y_CHANCE)
    print(df_ch.to_string(index=False))
    plot_measures_oldnew(df_old, df_new)

if __name__ == '__main__':
    main()
