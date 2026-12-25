# -*- coding: utf-8 -*-
"""图 27　簇状柱形折线图（对应教材「27 簇状柱形折线图」）

要点：两个年度做成簇状柱、同比增长率用折线挂在次坐标轴，
柱看「量」、线看「速度」，是经营分析里最常见的组合图。

运行： python charts/chart27_clustered_bar_line.py
输出： outputs/27_簇状柱形折线图.png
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
    YELLOW,
    chip,
    clean_axes,
    gradient_bar,
    mix,
    new_figure,
    pct,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「27 簇状柱形折线图」B2:E8）
REGION = ["华北", "华南", "东北", "西北", "西南", "华东"]
S2022 = [2354, 1902, 3524, 2698, 2896, 2563]
S2021 = [2021, 1563, 3213, 2531, 2631, 2361]
YOY = [0.16, 0.22, 0.10, 0.07, 0.10, 0.09]


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.075, 0.145, 0.855, 0.60])
    ax.set_xlim(-0.6, len(REGION) - 0.4)
    ax.set_ylim(0, 5800)

    x = np.arange(len(REGION))
    for xi, a, b in zip(x, S2022, S2021):
        gradient_bar(ax, xi - 0.16, a, 0.26, BLUE, CYAN)
        ax.bar(xi + 0.17, b, width=0.24, color=RED, zorder=3)
        ax.text(xi - 0.16, a - 70, f"{a}", ha="center", va="top", fontsize=8.6,
                color=TEXT, zorder=6)
        ax.text(xi + 0.17, b - 70, f"{b}", ha="center", va="top", fontsize=8.6,
                color=TEXT, zorder=6)

    ax.set_yticks([])
    ax.set_xticks(x)
    ax.set_xticklabels(REGION, fontsize=11, color=SUBTEXT)
    clean_axes(ax, ygrid=False, bottom=True)
    ax.tick_params(axis="x", pad=14)

    ax2 = ax.twinx()
    vmin, vmax = min(YOY), max(YOY)
    band = (vmax - vmin) / (0.91 - 0.70)
    lo = vmin - 0.70 * band
    ax2.set_ylim(lo, lo + band)
    ax2.plot(x, YOY, color=YELLOW, lw=1.8, marker="o", ms=5, mfc=YELLOW, mec=YELLOW, zorder=6)
    for xi, r in zip(x, YOY):
        ax2.text(xi, r + band * 0.035, pct(r, 0), ha="center", va="bottom",
                 fontsize=9, color=TEXT, zorder=7)
    ax2.set_yticks([])
    for s in ("top", "right", "left", "bottom"):
        ax2.spines[s].set_visible(False)
    ax2.tick_params(length=0)

    chip(ax, 0.845, 1.055, "2022", fc=mix(BLUE, "#000000", 0.25), ec=CYAN, size=8.8,
         transform=ax.transAxes, pad=0.30)
    chip(ax, 0.925, 1.055, "2021", fc=mix(RED, "#000000", 0.35), ec=RED, size=8.8,
         transform=ax.transAxes, pad=0.30)

    titles(
        fig,
        "上半年各月商品销量同比去年情况",
        "2022年相比于2021年销量都有提升，半年整体提升17%",
        "*注：数据来源于公司销售系统，统计日期截至2022.06.30",
    )
    return save(fig, "27_簇状柱形折线图")


if __name__ == "__main__":
    print("已生成：", main())
