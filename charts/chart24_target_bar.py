# -*- coding: utf-8 -*-
"""图 24　目标柱形图（对应教材「24 目标柱形图」）

要点：每根实心渐变柱代表实际销量，外面套一个更高的「空心框」表示目标，
当实心柱没顶到框口即为未达标，一眼可判「差多少」。

运行： python charts/chart24_target_bar.py
输出： outputs/24_目标柱形图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
from matplotlib.patches import Rectangle

from common.chart_style import (
    BLUE,
    CYAN,
    LIGHT_BLUE,
    SUBTEXT,
    TEXT,
    chip,
    clean_axes,
    gradient_bar,
    new_figure,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「24 目标柱形图」B2:D8）
GOODS = ["口红", "面膜", "隔离", "防晒", "精华", "面霜"]
ACTUAL = [653, 523, 648, 856, 714, 785]
TARGET = [700, 500, 600, 900, 600, 600]


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.085, 0.145, 0.86, 0.585])
    ax.set_xlim(-0.6, len(GOODS) - 0.4)
    ax.set_ylim(0, 1080)

    x = np.arange(len(GOODS))
    for xi, a, t in zip(x, ACTUAL, TARGET):
        # 目标：宽一点的空心框
        ax.bar(xi, t, width=0.40, facecolor="none", edgecolor=LIGHT_BLUE,
               linewidth=1.6, zorder=2)
        # 实际：窄一点的渐变柱
        gradient_bar(ax, xi, a, 0.22, BLUE, CYAN, zorder=3)
        ax.text(xi, max(a, t) + 28, f"{a}", ha="center", va="bottom",
                fontsize=9.5, color=TEXT)

    ax.set_yticks([])
    ax.set_xticks(x)
    ax.set_xticklabels(GOODS, fontsize=11, color=SUBTEXT)
    clean_axes(ax, ygrid=False, bottom=True)
    ax.tick_params(axis="x", pad=14)

    # 图例：空心框 + 实心柱
    ax.add_patch(Rectangle((0.055, 1.02), 0.018, 0.035, transform=ax.transAxes,
                           facecolor="none", edgecolor=LIGHT_BLUE, linewidth=1.4,
                           clip_on=False))
    ax.text(0.082, 1.037, "目标销量", transform=ax.transAxes, va="center",
            fontsize=9, color=SUBTEXT)
    ax.add_patch(Rectangle((0.20, 1.025), 0.012, 0.028, transform=ax.transAxes,
                           facecolor=BLUE, edgecolor="none", clip_on=False))
    ax.text(0.222, 1.037, "实际销量", transform=ax.transAxes, va="center",
            fontsize=9, color=SUBTEXT)

    titles(
        fig,
        "2022年上半年各商品销量完成情况",
        "防晒整体销量最好，达到856，面霜远超目标，超额完成30%",
        "*注：数据来源于公司销售系统，统计日期截至2022.06.30",
    )
    return save(fig, "24_目标柱形图")


if __name__ == "__main__":
    print("已生成：", main())
