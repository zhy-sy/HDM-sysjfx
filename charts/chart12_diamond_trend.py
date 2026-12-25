# -*- coding: utf-8 -*-
"""图 12　菱形走势图（对应教材「12 菱形走势图」）

要点：用「细竖线 + 菱形顶点」代替柱形，顶部标注完成率，
整体更轻，适合表达「比例型」指标的走势。

运行： python charts/chart12_diamond_trend.py
输出： outputs/12_菱形走势图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    BG,
    RED,
    SUBTEXT,
    TEXT,
    clean_axes,
    new_figure,
    pct,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「12 菱形走势图」B2:C10）
MONTHS = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月"]
RATE = [0.536, 0.498, 0.527, 0.708, 0.609, 0.496, 0.586, 0.704]


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.075, 0.135, 0.875, 0.625])
    ax.set_xlim(-0.6, len(MONTHS) - 0.4)
    ax.set_ylim(0, 0.82)

    x = np.arange(len(MONTHS))
    for xi, v in zip(x, RATE):
        ax.plot([xi, xi], [0, v], color=RED, lw=1.3, zorder=3)
        ax.scatter([xi], [v], s=42, marker="D", facecolor=BG, edgecolor=RED,
                   linewidth=1.8, zorder=5)
        ax.text(xi, v + 0.045, pct(v, 2), ha="center", va="bottom", fontsize=9.5, color=TEXT)

    ax.set_xticks(x)
    ax.set_xticklabels(MONTHS, fontsize=11, color=SUBTEXT)
    ax.set_yticks([])
    clean_axes(ax, ygrid=False, bottom=True)
    ax.tick_params(axis="x", pad=12)

    titles(
        fig,
        "2022年1-8月公司计划完成率",
        "公司整体完成率55%，4月和8月超过70%，2月和6月较低未过半",
        "*注：数据来源于公司销售系统，统计日期截至2022.08.31",
    )
    return save(fig, "12_菱形走势图")


if __name__ == "__main__":
    print("已生成：", main())
