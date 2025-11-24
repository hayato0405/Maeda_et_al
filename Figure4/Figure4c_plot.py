import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import itertools
from scipy.stats import wilcoxon, mannwhitneyu

datasets = {
    "neutral_initial": {
        "session1": [
            (0.806, 0.754, -0.0269),
            (0.811, 0.992, 0.0675),
            (0.786, 0.840, -0.1550),
            (0.840, 0.994, -0.0543),
            (0.811, 0.989, 0.0947),
            (0.790, 0.779, 0.0627),
            (0.801, 0.945, 0.0185),
            (0.815, 0.744, -0.1092),
            (0.836, 0.982, 0.0000),
            (0.831, 0.970, 0.0199),
        ],
        "session2": [
            (0.816, 0.746, 0.0113),
            (0.821, 0.989, 0.0888),
            (0.827, 0.825, 0.0026),
            (0.811, 0.995, -0.0543),
            (0.804, 0.988, -0.0918),
            (0.838, 0.806, 0.0845),
            (0.839, 0.924, 0.0143),
            (0.832, 0.748, -0.0715),
            (0.804, 0.984, 0.2117),
            (0.805, 0.953, -0.0213),
        ],
        "session3": [
            (0.827, 0.739, 0.0947),
            (0.839, 1.000, 0.0511),
            (0.805, 0.833, -0.0650),
            (0.817, 0.984, -0.0294),
            (0.809, 0.982, -0.0057),
            (0.861, 0.849, -0.0044),
            (0.782, 0.913, 0.0318),
            (0.799, 0.706, -0.0125),
            (0.833, 0.980, 0.0113),
            (0.831, 0.948, 0.0471),
        ],
        "session4": [
            (0.800, 0.752, 0.1369),
            (0.834, 0.996, 0.0491),
            (0.796, 0.817, 0.0027),
            (0.810, 0.989, -0.0337),
            (0.862, 0.990, -0.0111),
            (0.839, 0.821, 0.0047),
            (0.833, 0.940, 0.1705),
            (0.821, 0.729, -0.1492),
            (0.803, 0.984, 0.0973),
            (0.838, 0.953, 0.0335),
        ],
        "session5": [
            (0.807, 0.738, 0.1014),
            (0.777, 0.992, 0.0128),
            (0.824, 0.858, -0.0824),
            (0.811, 0.997, -0.0380),
            (0.821, 0.996, -0.0873),
            (0.797, 0.785, -0.0494),
            (0.853, 0.924, 0.0156),
            (0.823, 0.701, -0.0342),
            (0.819, 0.983, 0.0031),
            (0.817, 0.948, -0.0788),
        ],
    },

    "neutral": {
        "session1": [
            (0.804, 0.668, -0.0393),
            (0.801, 0.732, -0.0178),
            (0.801, 0.758, -0.1622),
            (0.812, 0.836, -0.0144),
            (0.806, 0.675, -0.0302),
            (0.805, 0.711, -0.0331),
            (0.825, 0.728, -0.0844),
            (0.817, 0.721, -0.0018),
            (0.824, 0.703, 0.0298),
            (0.848, 0.608, -0.0504),
        ],
        "session2": [
            (0.855, 0.653, -0.0128),
            (0.825, 0.735, -0.1414),
            (0.835, 0.716, -0.1003),
            (0.850, 0.846, 0.0294),
            (0.802, 0.665, 0.0288),
            (0.841, 0.684, 0.0317),
            (0.823, 0.699, -0.1726),
            (0.809, 0.721, 0.0480),
            (0.824, 0.701, -0.0998),
            (0.825, 0.631, -0.0186),
        ],
        "session3": [
            (0.834, 0.678, -0.0563),
            (0.832, 0.782, -0.0623),
            (0.861, 0.764, -0.0398),
            (0.813, 0.775, -0.0082),
            (0.825, 0.659, 0.0054),
            (0.780, 0.664, -0.0058),
            (0.805, 0.677, -0.1059),
            (0.822, 0.733, 0.0126),
            (0.861, 0.715, -0.1180),
            (0.839, 0.608, 0.0478),
        ],
        "session4": [
            (0.814, 0.644, -0.0109),
            (0.801, 0.727, -0.0389),
            (0.801, 0.746, -0.0599),
            (0.827, 0.816, 0.0184),
            (0.821, 0.658, -0.0075),
            (0.840, 0.742, 0.0007),
            (0.849, 0.724, -0.1984),
            (0.826, 0.749, 0.0447),
            (0.799, 0.724, -0.0127),
            (0.786, 0.641, -0.0681),
        ],
        "session5": [
            (0.842, 0.657, -0.1195),
            (0.814, 0.719, -0.0993),
            (0.805, 0.738, 0.0227),
            (0.847, 0.781, 0.0095),
            (0.842, 0.659, -0.0511),
            (0.811, 0.708, 0.0611),
            (0.813, 0.670, -0.0677),
            (0.805, 0.698, 0.0643),
            (0.826, 0.689, 0.1001),
            (0.842, 0.626, 0.0166),
        ],
    },

    "repeat": {
        "session1": [
            (0.793, 0.594, -0.0060),
            (0.790, 0.683, -0.0377),
            (0.794, 0.527, -0.0559),
            (0.819, 0.555, -0.0828),
            (0.814, 0.609, 0.1074),
            (0.807, 0.536, -0.0355),
            (0.843, 0.527, 0.0266),
            (0.821, 0.558, 0.0141),
            (0.838, 0.570, -0.0122),
            (0.834, 0.778, 0.0118),
        ],
        "session2": [
            (0.859, 0.590, 0.1049),
            (0.831, 0.696, 0.1282),
            (0.836, 0.548, 0.1073),
            (0.861, 0.592, -0.0064),
            (0.813, 0.533, 0.0262),
            (0.856, 0.533, 0.0164),
            (0.813, 0.501, 0.0027),
            (0.808, 0.546, 0.0401),
            (0.823, 0.552, -0.0094),
            (0.803, 0.762, -0.0481),
        ],
        "session3": [
            (0.831, 0.615, 0.1845),
            (0.840, 0.684, 0.0116),
            (0.851, 0.548, 0.0910),
            (0.811, 0.565, 0.0667),
            (0.825, 0.547, 0.1024),
            (0.783, 0.549, -0.0356),
            (0.804, 0.579, 0.0622),
            (0.823, 0.548, 0.0395),
            (0.861, 0.603, -0.0954),
            (0.831, 0.739, -0.0592),
        ],
        "session4": [
            (0.823, 0.548, 0.1401),
            (0.810, 0.613, -0.0203),
            (0.799, 0.540, 0.0458),
            (0.829, 0.545, -0.1029),
            (0.822, 0.561, -0.0288),
            (0.839, 0.547, 0.0235),
            (0.835, 0.517, 0.0229),
            (0.828, 0.481, 0.0683),
            (0.802, 0.564, -0.0273),
            (0.786, 0.710, 0.0497),
        ],
        "session5": [
            (0.838, 0.610, 0.1210),
            (0.822, 0.661, 0.0477),
            (0.816, 0.499, 0.0532),
            (0.842, 0.518, 0.1272),
            (0.837, 0.537, -0.0477),
            (0.820, 0.568, -0.0210),
            (0.800, 0.566, -0.0470),
            (0.811, 0.526, -0.0056),
            (0.834, 0.554, -0.0054),
            (0.845, 0.722, -0.0887),
        ],
    },

    "alternate": {
        "session1": [
            (0.771, 0.766, 0.2108),
            (0.793, 0.757, 0.2674),
            (0.805, 0.744, 0.1622),
            (0.812, 0.750, 0.3784),
            (0.827, 0.724, 0.2925),
            (0.816, 0.741, 0.1913),
            (0.825, 0.771, 0.1727),
            (0.792, 0.748, 0.4528),
            (0.809, 0.778, 0.4721),
            (0.808, 0.794, 0.1530),
        ],
        "session2": [
            (0.829, 0.784, 0.3675),
            (0.821, 0.765, 0.3281),
            (0.823, 0.766, 0.4025),
            (0.862, 0.784, 0.3269),
            (0.801, 0.762, 0.2749),
            (0.837, 0.785, 0.5225),
            (0.823, 0.778, 0.2237),
            (0.794, 0.732, 0.3026),
            (0.808, 0.752, 0.3379),
            (0.820, 0.771, 0.3451),
        ],
        "session3": [
            (0.816, 0.786, 0.4293),
            (0.820, 0.763, 0.4295),
            (0.853, 0.759, 0.2523),
            (0.810, 0.744, 0.2841),
            (0.811, 0.749, 0.4850),
            (0.772, 0.728, 0.3444),
            (0.801, 0.738, 0.4196),
            (0.821, 0.743, 0.2967),
            (0.852, 0.776, 0.3377),
            (0.835, 0.762, 0.5828),
        ],
        "session4": [
            (0.817, 0.784, 0.2249),
            (0.800, 0.773, 0.2979),
            (0.794, 0.750, 0.3846),
            (0.824, 0.768, 0.7127),
            (0.811, 0.755, 0.3155),
            (0.836, 0.779, 0.3909),
            (0.840, 0.768, 0.2843),
            (0.842, 0.756, 0.2510),
            (0.800, 0.723, 0.3040),
            (0.773, 0.737, 0.5206),
        ],
        "session5": [
            (0.824, 0.779, 0.2438),
            (0.805, 0.773, 0.3575),
            (0.793, 0.740, 0.1882),
            (0.824, 0.753, 0.2281),
            (0.824, 0.759, 0.3804),
            (0.809, 0.760, 0.5558),
            (0.800, 0.776, 0.1702),
            (0.801, 0.740, 0.6074),
            (0.833, 0.751, 0.5160),
            (0.814, 0.751, 0.2907),
        ],
    }
}

order = ["neutral_initial", "neutral", "repeat", "alternate"]
def rgb_to_mpl(rgb):
    rgb = rgb.replace("rgb(", "").replace(")", "")
    r, g, b = [int(x.strip()) for x in rgb.split(",")]
    return (r/255.0, g/255.0, b/255.0)

color_map = {
    "initial":   rgb_to_mpl("rgb(51, 69, 204)"),
    "neutral":   rgb_to_mpl("rgb(242, 94, 13)"),
    "repeat":    rgb_to_mpl("rgb(58, 174, 73)"),
    "alternate": rgb_to_mpl("rgb(226, 8, 129)"),
}
condition_to_key = {
    "neutral_initial": "initial",
    "neutral": "neutral",
    "repeat": "repeat",
    "alternate": "alternate",
}

def remove_outliers(values):
    s = pd.Series(values)
    q1, q3 = s.quantile(0.25), s.quantile(0.75)
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    return [v for v in values if lower <= v <= upper]

metrics = {
    "acc_current": {
        cond: [
            np.mean([datasets[cond][session][i][0] for session in datasets[cond]])
            for i in range(10)
        ]
        for cond in datasets
    },
    "acc_prev": {
        cond: [
            np.mean([datasets[cond][session][i][1] for session in datasets[cond]])
            for i in range(10)
        ]
        for cond in datasets
    },
    "abs(cosine_mean)": {
        cond: [
            np.mean([abs(datasets[cond][session][i][2]) for session in datasets[cond]])
            for i in range(10)
        ]
        for cond in datasets
    },
}

from scipy.stats import wilcoxon, mannwhitneyu
import itertools

def draw_boxplot_colored(metric_name, metric_dict):
    fig, ax = plt.subplots(figsize=(4,5))

    data = [metric_dict[cond] for cond in order]

    bp = ax.boxplot(
        data,
        widths=0.5,
        patch_artist=True,
        showfliers=False
    )

    for i, box in enumerate(bp['boxes']):
        cond = order[i]
        key = condition_to_key[cond]
        color = color_map[key]
        box.set(facecolor="white", edgecolor=color, linewidth=1.2)
    for i, whisker in enumerate(bp['whiskers']):
        cond = order[i//2]
        key = condition_to_key[cond]
        color = color_map[key]
        whisker.set(color=color, linewidth=0.8)
    for i, cap in enumerate(bp['caps']):
        cond = order[i//2]
        key = condition_to_key[cond]
        color = color_map[key]
        cap.set(color=color, linewidth=0.8)
    for i, median in enumerate(bp['medians']):
        cond = order[i]
        key = condition_to_key[cond]
        color = color_map[key]
        median.set(color=color, linewidth=1.2)

    for i, cond in enumerate(order, start=1):
        vals = remove_outliers(metric_dict[cond])
        x = np.random.uniform(i-0.075, i+0.075, size=len(vals))
        if len(vals) > 0:
            ax.scatter(x, vals, s=15, color="black", alpha=0.5, marker="o", zorder=3)

    ax.set_xticks(range(1, len(order)+1))
    ax.set_xticklabels(order)
    ax.set_xlabel("")
    ax.set_ylabel(metric_name)
    ax.tick_params(axis='both', direction='in')

    if metric_name == "abs(cosine_mean)":
        ax.axhline(y=0, linestyle="--", color="black", linewidth=0.8)

    y_max = max([max(remove_outliers(metric_dict[cond])) for cond in order])
    h = 0.05 
    num_annot = 0
    for cond1, cond2 in itertools.combinations(order, 2):
        data1 = np.array(metric_dict[cond1], dtype=float)
        data2 = np.array(metric_dict[cond2], dtype=float)
        try:
            _, p = wilcoxon(data1, data2)
        except Exception:
            try:
                _, p = mannwhitneyu(data1, data2, alternative="two-sided")
            except Exception:
                continue
        if p < 0.01:
            i, j = order.index(cond1)+1, order.index(cond2)+1
            y = y_max + h * (num_annot+1)
            ax.plot([i, i, j, j], [y, y+h*0.2, y+h*0.2, y], lw=1.2, c="black")
            ax.text((i+j)/2, y+h*0.25, "*", ha="center", va="bottom", color="black", fontsize=14)
            num_annot += 1

    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    for name, mdict in metrics.items():
        draw_boxplot_colored(name, mdict)
        for cond1, cond2 in itertools.combinations(order, 2):
            data1 = np.array(mdict[cond1], dtype=float)
            data2 = np.array(mdict[cond2], dtype=float)
            try:
                stat, p = wilcoxon(data1, data2)
                method = "wilcoxon"
            except Exception:
                try:
                    stat, p = mannwhitneyu(data1, data2, alternative="two-sided")
                    method = "mannwhitneyu(fallback)"
                except Exception:
                    stat, p = np.nan, np.nan
                    method = "error"
            print(f"{cond1} vs {cond2}: method={method}, stat={stat:.4f}, p={p:.6f}")

        for cond in order:
            data = np.array(mdict[cond], dtype=float)
            try:
                stat, p = wilcoxon(data - 0.5) 
                print(f"{cond} vs 0.5: stat={stat:.4f}, p={p:.6f}")
            except Exception as e:
                print(f"{cond} vs 0.5: Wilcoxon error ({e})")