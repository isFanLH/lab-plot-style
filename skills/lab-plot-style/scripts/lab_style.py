"""课题组统一绘图样式。用法见 SKILL.md。改规范时，只改本文件和 SKILL.md 里的参数表。"""
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager

BLACK, RED, BAND = "#000000", "#CC0000", "#F0F0F0"
GROUPS = [("#5B8BD0", "o"), ("#A94A4F", "s"), ("#E3AC55", "^")]  # 颜色、形状

mpl.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Liberation Serif", "STIXGeneral"],
    "mathtext.fontset": "stix",
    "font.size": 8, "axes.labelsize": 9, "legend.fontsize": 8,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "axes.linewidth": 0.7, "axes.labelpad": 3, "axes.grid": False,
    "axes.spines.top": True, "axes.spines.right": True,
    "xtick.direction": "in", "ytick.direction": "in",
    "xtick.major.size": 1.5, "ytick.major.size": 1.5,
    "xtick.major.width": 0.7, "ytick.major.width": 0.7,
    "xtick.top": False, "ytick.right": False,
    "xtick.minor.visible": False, "ytick.minor.visible": False,
    "lines.linewidth": 1.2, "lines.markersize": 3,
    "legend.frameon": False, "legend.handlelength": 2.0,
    "legend.handletextpad": 0.5, "legend.columnspacing": 1.0,
    "legend.labelspacing": 0.2, "legend.borderpad": 0.1,
    "savefig.dpi": 600, "savefig.bbox": "standard",
    "pdf.fonttype": 42, "svg.fonttype": "none",
})

if "Times New Roman" not in {f.name for f in font_manager.fontManager.ttflist}:
    print("提示：没有找到 Times New Roman，已改用替代字体，终稿请换电脑重新导出。")


def new_fig(ncols=1, width=88, height=66, **kwargs):
    """新建一行 ncols 个子图，宽和高的单位是 mm。"""
    return plt.subplots(1, ncols, figsize=(width / 25.4, height / 25.4),
                        layout="constrained", **kwargs)


def line(ax, x, y, label=None, **kwargs):
    """理论或基准：黑色实线。"""
    return ax.plot(x, y, **{"color": BLACK, "label": label, **kwargs})


def ring(ax, x, y, label=None, **kwargs):
    """对比或验证：红色空心圆。"""
    return ax.plot(x, y, **{"linestyle": "none", "marker": "o",
                            "markerfacecolor": "none", "markeredgecolor": RED,
                            "markeredgewidth": 0.7, "markersize": 3,
                            "label": label, **kwargs})


def group(ax, x, y, i, label=None, **kwargs):
    """第 i 组散点，i 取 0、1、2。"""
    if not 0 <= i < len(GROUPS):
        raise ValueError(f"规范只定义了 {len(GROUPS)} 组颜色，请分子图或先商定新颜色")
    color, marker = GROUPS[i]
    return ax.plot(x, y, **{"linestyle": "none", "marker": marker, "color": color,
                            "alpha": 0.8, "markeredgewidth": 0, "markersize": 2.6,
                            "label": label, **kwargs})


def band(ax, y0, y1):
    """灰色水平区间，如带隙，放在最底层。"""
    return ax.axhspan(y0, y1, color=BAND, linewidth=0, zorder=0)


def legend_top(ax, ncol=3):
    """图例放在坐标框上方居中。"""
    return ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0),
                     ncol=ncol, borderaxespad=0.2)


def save(fig, name, pdf=False):
    """导出 600 dpi 的 name.png；需要矢量图时传 pdf=True，另存 name.pdf。"""
    fig.savefig(f"{name}.png")
    if pdf:
        fig.savefig(f"{name}.pdf")
