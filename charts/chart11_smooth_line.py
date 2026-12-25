# -*- coding: utf-8 -*-
"""图 11　平滑折线图（对应教材「11 平滑折线图」）

要点：用样条平滑的折线表现月度销量走势，峰值处画一条竖向虚线标注；
横轴下方用两段彩色色带区分 2021 / 2022 两个年份区间。

运行： python charts/chart11_smooth_line.py
输出： outputs/11_平滑折线图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
from matplotlib.patches import Rectangle

from common.chart_style import (
    BG,
    MINT,
    SUBTEXT,
    TEXT,
    YELLOW,
    clean_axes,
    new_figure,
    save,
    smooth_xy,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「11 平滑折线图」B2:D13）
LABELS = ["5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月", "1月", "2月", "3月"]
SALES = [146, 198, 296, 412, 506, 615, 789, 1021, 3782, 3215, 2936]
LINE = "#F2603C"


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.085, 0.185, 0.875, 0.585])
    ax.set_xlim(-0.35, len(SALES) - 0.65)
    ax.set_ylim(0, 4000)

    x = np.arange(len(SALES))
    xs, ys = smooth_xy(x, np.array(SALES, dtype=float), n=520)
    ax.plot(xs, ys, color=LINE, lw=2.2, zorder=4, solid_capstyle="round")

    # 峰值标注
    peak = int(np.argmax(SALES))
    ax.plot([x[peak], x[peak]], [0, SALES[peak] - 90], color="#F2603C", lw=0.9,
            linestyle=(0, (4, 4)), alpha=0.75, zorder=2)
    ax.text(x[peak], SALES[peak] + 90, f"{SALES[peak]}", ha="center", va="bottom",
            fontsize=9.5, color=TEXT)

    # 横轴下方的年份色带
    ax.add_patch(Rectangle((-0.42, -0.175), 8.05, 0.075, transform=ax.get_xaxis_transform(),
                           facecolor=MINT, edgecolor="none", clip_on=False, zorder=2))
    ax.add_patch(Rectangle((7.55, -0.175), 3.0, 0.075, transform=ax.get_xaxis_transform(),
                           facecolor=YELLOW, edgecolor="none", clip_on=False, zorder=2))
    ax.text(3.6, -0.137, "2021", transform=ax.get_xaxis_transform(),
            ha="center", va="center", fontsize=10.5, color="#0F3B49", zorder=3)
    ax.text(9.05, -0.137, "2022", transform=ax.get_xaxis_transform(),
            ha="center", va="center", fontsize=10.5, color="#4A3208", zorder=3)

    ax.set_yticks([0, 1000, 2000, 3000, 4000])
    ax.set_yticklabels(["0", "1,000", "2,000", "3,000", "4,000"], fontsize=9.5,
                       color="#F08A6E")
    ax.set_xticks(x)
    ax.set_xticklabels(LABELS, fontsize=10.5, color=SUBTEXT)
    clean_axes(ax, ygrid=False, bottom=True)

    titles(
        fig,
        "化妆品品类月度销量走势",
        "2022年销量迅速增加，1月最高，销量达到3782",
        "*注：数据来源于公司销售系统，统计日期截至2022.03.31",
    )
    return save(fig, "11_平滑折线图")


if __name__ == "__main__":
    print("已生成：", main())
