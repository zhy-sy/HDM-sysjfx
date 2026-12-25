# -*- coding: utf-8 -*-
"""图 26　柱形圆（对应教材「26 柱形圆」）

要点：柱形表示销量、柱顶上方一枚「圆点」承载同比百分比，
用圆形与柱形的形状差异，把「量」和「率」放在同一张图里而不混淆。

运行： python charts/chart26_bar_circle.py
输出： outputs/26_柱形圆.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    RED,
    SUBTEXT,
    TEXT,
    clean_axes,
    new_figure,
    pct,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「26 柱形圆」B2:E8）
REGION = ["华北", "华南", "东北", "西北", "西南", "华东"]
SALES = [2354, 1902, 3524, 2698, 2896, 2563]
YOY = [0.12, 0.25, 0.16, 0.21, 0.18, 0.25]

CIRCLE_Y = 4350
CIRCLE_C = "#1B6FB5"


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.075, 0.135, 0.87, 0.60])
    ax.set_xlim(-0.6, len(REGION) - 0.4)
    ax.set_ylim(0, 4900)

    x = np.arange(len(REGION))
    for xi, v, r in zip(x, SALES, YOY):
        ax.bar(xi, v, width=0.30, color=RED, zorder=3)
        ax.text(xi, v + 80, f"{v}", ha="center", va="bottom", fontsize=9.5, color=TEXT)
        ax.scatter([xi], [CIRCLE_Y], s=980, facecolor=CIRCLE_C, edgecolor="none", zorder=4)
        ax.text(xi, CIRCLE_Y, pct(r, 0), ha="center", va="center", fontsize=9, color=TEXT,
                zorder=5)

    ax.set_yticks([])
    ax.set_xticks(x)
    ax.set_xticklabels(REGION, fontsize=11, color=SUBTEXT)
    clean_axes(ax, ygrid=False, bottom=True)
    ax.tick_params(axis="x", pad=12)

    titles(
        fig,
        "各区域上半年销量以同比",
        "东北区域销量持续保持第一，华东和华南同比去年增长最多",
        "*注：数据来源于公司销售系统，统计日期截至2022.06.30",
    )
    return save(fig, "26_柱形圆")


if __name__ == "__main__":
    print("已生成：", main())
