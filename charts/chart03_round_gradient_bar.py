# -*- coding: utf-8 -*-
"""图 03　渐变圆角柱形图（对应教材「3 渐变圆角柱形图」）

要点：细长「胶囊形」柱体（两端半圆）承载竖直渐变，
柱顶引出一条短引导线接数值气泡，整体轻盈。

运行： python charts/chart03_round_gradient_bar.py
输出： outputs/03_渐变圆角柱形图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    BLUE,
    CARD,
    CYAN,
    SUBTEXT,
    TEXT,
    chip,
    clean_axes,
    dot,
    gradient_bar,
    new_figure,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「3 渐变圆角柱形图」B2:C8）
GOODS = ["口红", "面膜", "隔离", "防晒", "精华", "面霜"]
SALES = [653, 523, 648, 856, 714, 785]


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.095, 0.145, 0.865, 0.635])
    # 先固定坐标范围，胶囊半径依赖 data->pixel 比例，必须在画柱之前设定
    ax.set_xlim(-0.6, len(GOODS) - 0.4)
    ax.set_ylim(0, 1200)

    x = np.arange(len(GOODS))
    for xi, v in zip(x, SALES):
        gradient_bar(ax, xi, v, 0.105, BLUE, CYAN, rounded=True)
        # 柱顶圆点 + 引导线 + 数值气泡
        dot(ax, xi, v, size=22, fc=CYAN, ec=CYAN, lw=0)
        ax.plot([xi, xi], [v, v + 55], color="#2C4A73", lw=1.0, zorder=6)
        chip(ax, xi, v + 78, f"{v}", fc=CARD, size=8.6, pad=0.34)

    ax.set_yticks([0, 200, 400, 600, 800, 1000, 1200])
    ax.set_yticklabels(["0", "200", "400", "600", "800", "1000", "1200"],
                       fontsize=10, color=SUBTEXT)
    ax.set_xticks(x)
    ax.set_xticklabels(GOODS, fontsize=11, color=SUBTEXT)
    clean_axes(ax, ygrid=True, bottom=True)

    titles(
        fig,
        "3月商品销量对比",
        "防晒销量最多，3月销量856；面膜最少，3月销量523",
        "*注：数据来源于公司销售系统，统计日期截至2022.03.31",
    )
    return save(fig, "03_渐变圆角柱形图")


if __name__ == "__main__":
    print("已生成：", main())
