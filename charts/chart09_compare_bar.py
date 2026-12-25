# -*- coding: utf-8 -*-
"""图 09　对比柱形图（对应教材「9 对比柱形图」）

要点：2021 / 2022 两根并排柱，柱间用带箭头的竖线标出「差值」，
直接把「少了多少」变成可读的图形元素。

运行： python charts/chart09_compare_bar.py
输出： outputs/09_对比柱形图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    BLUE,
    LIGHT_BLUE,
    SUBTEXT,
    TEXT,
    chip,
    clean_axes,
    new_figure,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「9 对比柱形图」B2:E7）
GOODS = ["口红", "面膜", "隔离", "防晒", "精华"]
S2021 = [3568, 4135, 4436, 4106, 4936]
S2022 = [2569, 3241, 2965, 3209, 3541]


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.075, 0.145, 0.875, 0.60])
    ax.set_xlim(-0.55, len(GOODS) - 0.45)
    ax.set_ylim(0, 5800)

    x = np.arange(len(GOODS))
    for xi, a, b in zip(x, S2021, S2022):
        ax.bar(xi - 0.20, a, width=0.34, color=BLUE, zorder=3)
        ax.bar(xi + 0.20, b, width=0.34, color=LIGHT_BLUE, zorder=3)
        ax.text(xi - 0.20, a + 90, f"{a}", ha="center", va="bottom", fontsize=9.5, color=TEXT)
        ax.text(xi + 0.20, b - 120, f"{b}", ha="center", va="top", fontsize=9.5, color=TEXT)

        # 差值箭头：从 2022 柱顶指向 2021 柱顶
        ax.annotate(
            "",
            xy=(xi + 0.05, a - 20),
            xytext=(xi + 0.05, b + 30),
            arrowprops=dict(arrowstyle="-|>", color=TEXT, lw=1.1, shrinkA=0, shrinkB=0),
            zorder=6,
        )
        ax.text(xi + 0.10, (a + b) / 2, f"{a - b}", ha="left", va="center",
                fontsize=9, color=TEXT, zorder=7)

    # 图例（左上角两个小方块）
    ax.scatter([-0.42], [5500], s=48, marker="s", color=BLUE, clip_on=False)
    ax.text(-0.36, 5500, "2021销量", va="center", fontsize=9.5, color=SUBTEXT)
    ax.scatter([0.10], [5500], s=48, marker="s", color=LIGHT_BLUE, clip_on=False)
    ax.text(0.16, 5500, "2022销量", va="center", fontsize=9.5, color=SUBTEXT)

    ax.set_yticks([])
    ax.set_xticks(x)
    ax.set_xticklabels(GOODS, fontsize=11, color=SUBTEXT)
    clean_axes(ax, ygrid=False, bottom=True)
    ax.tick_params(axis="x", pad=14)

    titles(
        fig,
        "2022年商品对比去年销售情况",
        "商品整体比去年销量有所下降，其中隔离下降最多，下降33%",
        "*注：数据来源于公司销售系统，统计日期截至2022.01.01",
    )
    return save(fig, "09_对比柱形图")


if __name__ == "__main__":
    print("已生成：", main())
