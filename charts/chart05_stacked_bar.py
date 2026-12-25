# -*- coding: utf-8 -*-
"""图 05　层叠柱形图（对应教材「5 层叠柱形图」）

要点：同一季度内「销售额」用宽的深蓝渐变柱、「利润额」用窄的红色柱并排，
形成主次分明的层叠观感；顶部标注数值，右上角用小标签块代替图例。

运行： python charts/chart05_stacked_bar.py
输出： outputs/05_层叠柱形图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    BLUE,
    CYAN,
    RED,
    SUBTEXT,
    TEXT,
    chip,
    clean_axes,
    gradient_bar,
    mix,
    new_figure,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「5 层叠柱形图」B2:D8）
QUARTER = ["2021Q1", "Q2", "Q3", "Q4", "2022Q1", "Q2"]
SALES = [3121, 4086, 4321, 4601, 4936, 4231]
PROFIT = [1020, 1421, 1502, 1623, 1781, 1432]


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.075, 0.145, 0.86, 0.62])
    ax.set_xlim(-0.6, len(QUARTER) - 0.4)
    ax.set_ylim(0, 5600)

    x = np.arange(len(QUARTER))
    for xi, s, p in zip(x, SALES, PROFIT):
        gradient_bar(ax, xi - 0.155, s, 0.30, BLUE, CYAN)
        ax.bar(xi + 0.175, p, width=0.20, color=RED, zorder=3)
        ax.text(xi - 0.155, s + 110, f"{s}", ha="center", va="bottom", fontsize=9.5, color=TEXT)
        ax.text(xi + 0.175, p + 110, f"{p}", ha="center", va="bottom", fontsize=9.5, color=TEXT)

    # 用两个小标签块代替图例，放在绘图区左上角（坐标以 axes 比例给出）
    chip(ax, 0.82, 1.045, "销售额", fc=mix(BLUE, "#000000", 0.35), size=9,
         ec=CYAN, lw=0.9, transform=ax.transAxes, zorder=9)
    chip(ax, 0.93, 1.045, "利润额", fc=mix(RED, "#000000", 0.55), size=9,
         ec=RED, lw=0.9, transform=ax.transAxes, zorder=9)

    ax.set_yticks([])
    ax.set_xticks(x)
    ax.set_xticklabels(QUARTER, fontsize=11, color=SUBTEXT)
    clean_axes(ax, ygrid=False, bottom=True)
    ax.tick_params(axis="x", pad=14)

    titles(
        fig,
        "2021年至今季度销售额(万)和利润额(万)",
        "2022年第二季度销售额首次出现下降，降幅达到15%",
        "*注：数据来源于公司销售系统，统计日期截至2022.06.30",
    )
    return save(fig, "05_层叠柱形图")


if __name__ == "__main__":
    print("已生成：", main())
