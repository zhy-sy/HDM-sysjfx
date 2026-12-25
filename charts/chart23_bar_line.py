# -*- coding: utf-8 -*-
"""图 23　柱形折线图（对应教材「23 柱形折线图」）

要点：柱子表示销量（主坐标轴），折线表示同比增长率（次坐标轴），
两轴各自独立，用「形状 + 颜色」双重区分两种量纲。

运行： python charts/chart23_bar_line.py
输出： outputs/23_柱形折线图.png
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
    pct,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「23 柱形折线图」B2:D8）
YEARS = ["2017", "2018", "2019", "2020", "2021", "2022"]
SALES = [1603, 2106, 2406, 3265, 3721, 3921]
YOY = [0.27, 0.31378665, 0.14245014, 0.35702411, 0.13966309, 0.05374899]


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.065, 0.145, 0.87, 0.60])
    ax.set_xlim(-0.6, len(YEARS) - 0.4)
    ax.set_ylim(0, 5400)

    x = np.arange(len(YEARS))
    for xi, v in zip(x, SALES):
        gradient_bar(ax, xi, v, 0.36, BLUE, CYAN)
        ax.text(xi, v - 90, f"{v}", ha="center", va="top", fontsize=9.5, color=TEXT, zorder=6)

    ax.set_yticks([])
    ax.set_xticks(x)
    ax.set_xticklabels(YEARS, fontsize=11, color=SUBTEXT)
    clean_axes(ax, ygrid=False, bottom=True)
    ax.tick_params(axis="x", pad=12)

    # 次坐标轴画同比折线：把折线整体压到画布上方 0.78~0.94 的带域内，避免与柱顶数值打架
    ax2 = ax.twinx()
    vmin, vmax = min(YOY), max(YOY)
    band = (vmax - vmin) / (0.94 - 0.78)
    lo = vmin - 0.78 * band
    ax2.set_ylim(lo, lo + band)
    ax2.plot(x, YOY, color=RED, lw=1.8, marker="o", ms=5, mfc=RED, mec=RED, zorder=6)
    for xi, r in zip(x, YOY):
        ax2.text(xi, r + band * 0.035, pct(r, 0), ha="center", va="bottom",
                 fontsize=9, color=TEXT, zorder=7)
    ax2.set_yticks([])
    for s in ("top", "right", "left", "bottom"):
        ax2.spines[s].set_visible(False)
    ax2.tick_params(length=0)

    # 图例
    chip(ax, 0.60, 1.06, "销售量", fc=mix(BLUE, "#000000", 0.2), ec=CYAN, size=9,
         transform=ax.transAxes, pad=0.34)
    chip(ax, 0.78, 1.06, "同比", fc=mix(RED, "#000000", 0.3), ec=RED, size=9,
         transform=ax.transAxes, pad=0.34)

    titles(
        fig,
        "近六年销售量及增长率",
        "平台销量近6年持续增长，但近两年增长率有所放缓",
        "*注：数据来源于公司销售系统",
    )
    return save(fig, "23_柱形折线图")


if __name__ == "__main__":
    print("已生成：", main())
