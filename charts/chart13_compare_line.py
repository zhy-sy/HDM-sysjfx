# -*- coding: utf-8 -*-
"""图 13　对比折线图（对应教材「13 对比折线图」）

要点：两个年度各一条折线、同一横轴，数值标注分置线上/线下，
图例放在右上角，避免与数据标签打架。

运行： python charts/chart13_compare_line.py
输出： outputs/13_对比折线图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    CYAN,
    LIGHT_BLUE,
    RED,
    SUBTEXT,
    TEXT,
    clean_axes,
    new_figure,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「13 对比折线图」B2:D8）
MONTHS = ["1月", "2月", "3月", "4月", "5月", "6月"]
S2021 = [1686, 1345, 1934, 1658, 1865, 1936]
S2022 = [1385, 1846, 1654, 1936, 2564, 2236]


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.10, 0.145, 0.845, 0.575])
    ax.set_xlim(-0.65, len(MONTHS) - 0.35)
    ax.set_ylim(0, 3100)

    x = np.arange(len(MONTHS))
    ax.plot(x, S2021, color=RED, lw=1.8, marker="o", ms=5, mfc="white",
            mec=RED, mew=1.6, zorder=4, label="2021年")
    ax.plot(x, S2022, color=CYAN, lw=1.8, marker="o", ms=5, mfc="white",
            mec=CYAN, mew=1.6, zorder=4, label="2022年")

    for xi, a, b in zip(x, S2021, S2022):
        # 2021 的标注放在点左侧、2022 放在点右侧，密集处也不会互相压字
        ax.text(xi - 0.09, a, f"{a}", ha="right", va="center", fontsize=9,
                color=LIGHT_BLUE, clip_on=False)
        ax.text(xi + 0.09, b, f"{b}", ha="left", va="center", fontsize=9,
                color=TEXT, clip_on=False)

    leg = ax.legend(loc="upper right", bbox_to_anchor=(0.99, 1.13), ncol=2,
                    frameon=False, fontsize=10, handlelength=2.2, columnspacing=1.6)
    for text, color in zip(leg.get_texts(), (RED, CYAN)):
        text.set_color(color)

    ax.set_yticks([0, 500, 1000, 1500, 2000, 2500, 3000])
    ax.set_yticklabels(["0", "500", "1000", "1500", "2000", "2500", "3000"],
                       fontsize=10, color=SUBTEXT)
    ax.set_xticks(x)
    ax.set_xticklabels(MONTHS, fontsize=11, color=SUBTEXT)
    clean_axes(ax, ygrid=True, bottom=True)

    titles(
        fig,
        "2022年上半年各月同比去年销量",
        "上半年同比去年增长明显，5月份同比增长最多，增长近40%",
        "*注：数据来源于公司销售系统，统计日期截至2022.06.30",
    )
    return save(fig, "13_对比折线图")


if __name__ == "__main__":
    print("已生成：", main())
