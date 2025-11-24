import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu, wilcoxon

box_colors = [
    (58/255, 174/255,  73/255),   
    (226/255,   8/255, 129/255)  
]

def load_and_melt(path):
    with open(path, 'r', encoding='utf-8') as f:
        header1 = f.readline().strip().split(',')
        header2 = f.readline().strip().split(',')
        header3 = f.readline().strip().split(',')
    header1[0] = header1[0].lstrip('\ufeff')
    df_raw = pd.read_csv(path, skiprows=3, header=None)
    records = []
    for col in range(df_raw.shape[1]):
        measure = header1[col]
        region  = header2[col]
        trial   = header3[col]
        if not measure or measure.startswith('Unnamed'):
            continue
        for v in pd.to_numeric(df_raw[col], errors='coerce').dropna():
            records.append({
                'measure': measure,
                'region':  region,
                'trial':   trial,
                'value':   v
            })
    return pd.DataFrame.from_records(records)

def run_u_tests(df_long):
    results = []
    for m in ['choice', 'correct', 'outcome']:
        regions = df_long[df_long.measure==m].region.unique().tolist()
        for reg in regions:
            rep = df_long[(df_long.measure==m)&(df_long.region==reg)&(df_long.trial=='repeat')]['value']
            alt = df_long[(df_long.measure==m)&(df_long.region==reg)&(df_long.trial=='alternate')]['value']
            if len(rep)>0 and len(alt)>0:
                u_stat, p_val = mannwhitneyu(rep, alt, alternative='two-sided')
            else:
                u_stat, p_val = float('nan'), float('nan')
            results.append({
                'measure': m,
                'region':  reg,
                'U':       u_stat,
                'p-value': p_val
            })
    return pd.DataFrame(results)

def run_chance_tests(df_long):
    results = []
    for m in ['choice', 'correct', 'outcome']:
        regions = df_long[df_long.measure==m].region.unique().tolist()
        for reg in regions:
            for trial in ['repeat', 'alternate']:
                vals = df_long[(df_long.measure==m)&(df_long.region==reg)&(df_long.trial==trial)]['value']
                if len(vals) > 0:
                    stat, p_two = wilcoxon(vals - 0.5, zero_method='wilcox', alternative='two-sided')
                else:
                    stat, p_two = float('nan'), float('nan')
                results.append({
                    'measure':  m,
                    'region':   reg,
                    'trial':    trial,
                    'W':        stat,
                    'p-value':  f"{p_two:.2g}"
                })
    return pd.DataFrame(results)

def plot_measures(df_long):
    for m in ['choice', 'correct', 'outcome']:
        sub = df_long[df_long.measure==m]
        regs = sub.region.unique().tolist()
        data_plot = []
        positions = []
        for i, reg in enumerate(regs):
            rep = sub[(sub.trial=='repeat') & (sub.region==reg)]['value']
            alt = sub[(sub.trial=='alternate') & (sub.region==reg)]['value']
            data_plot += [rep.values, alt.values]
            positions += [i*3+1, i*3+2]

        palette = [box_colors[i % 2] for i in range(len(data_plot))]

        fig, ax = plt.subplots(figsize=(8, 4))
        bp = ax.boxplot(
            data_plot,
            positions=positions,
            widths=0.6,
            patch_artist=True,
            showfliers=False
        )

        ax.set_xlim(min(positions) - 1, max(positions) + 1)

        for i, box in enumerate(bp['boxes']):
            box.set_facecolor('none')
            box.set_edgecolor(palette[i])
            box.set_linewidth(0.5)

        for i in range(len(data_plot)):
            col = palette[i]
            bp['whiskers'][2*i].set(color=col, linewidth=0.5)
            bp['whiskers'][2*i+1].set(color=col, linewidth=0.5)
            bp['caps'][2*i].set(color=col, linewidth=0.5)
            bp['caps'][2*i+1].set(color=col, linewidth=0.5)
            bp['medians'][i].set(color=col, linewidth=0.5)

        rng = np.random.default_rng(0)  
        for pos, vals in zip(positions, data_plot):
            x_jitter = rng.uniform(-0.1, 0.1, size=len(vals))
            ax.scatter(np.full_like(vals, pos) + x_jitter,
                       vals,
                       color="black", s=10, alpha=0.7, zorder=3)

        ax.set_xticks([i*3+1.5 for i in range(len(regs))])
        ax.set_xticklabels(regs, rotation=45, ha='right')
        ax.set_xlabel('Region')
        ax.set_ylabel('Decoding Accuracy')
        ax.set_title(f'{m.capitalize()} measure: repeat (left) vs alternate (right)')
        ax.tick_params(axis='both', which='both', direction='in')
        plt.tight_layout()
        plt.ylim(0.4, 0.9)
        plt.axhline(y=0.5, linestyle="--", color="black")
        plt.show()
        
def main():
    path = 'ITI_decoding.csv'
    df_long = load_and_melt(path)
    df_u = run_u_tests(df_long)
    print('\n=== Mann–Whitney U tests (repeat vs alternate) ===')
    print(df_u.to_string(index=False))
    df_ch = run_chance_tests(df_long)
    print('\n=== Wilcoxon signed-rank tests vs 0.5 (two-sided) ===')
    print(df_ch.to_string(index=False))
    plot_measures(df_long)

if __name__ == '__main__':
    main()
