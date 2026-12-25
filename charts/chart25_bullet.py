# -*- coding: utf-8 -*-
"""图 25　子弹图（对应教材「25 子弹图」）

要点：背景是「及格 / 良好 / 优秀」三段区间（阶梯式堆叠），
前景一根细柱表示实际值、一条短横线表示目标值，是 KPI 汇报的经典图形。

运行： python charts/chart25_bullet.py
输出： outputs/25_子弹图.png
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
    GOLD,
    MUTED,
    SUBTEXT,
    TEAL,
    TEXT,
    chip,
    clean_axes,
    new_figure,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「25 子弹图」B3:G9）
GOODS = ["口红", "面膜", "隔离", "防晒", "精华", "面霜"]
ACTUAL = [653, 523, 648, 856, 714, 785]
TARGET = [700, 500, 600, 900, 600, 600]
PASS, GOOD, GREAT = 600, 200, 200     # 及格线 / 良好宽度 / 优秀宽度

C_PASS = "#2C6F8F"
C_GOOD = TEAL
C_GREAT = BLUE
ACTUAL_BAR = "#0E5DFF"


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.085, 0.145, 0.86, 0.585])
    ax.set_xlim(-0.6, len(GOODS) - 0.4)
    ax.set_ylim(0, 1200)

    x = np.arange(len(GOODS))
    for xi, a, t in zip(x, ACTUAL, TARGET):
        ax.bar(xi, PASS, width=0.46, color=C_PASS, zorder=2)
        ax.bar(xi, GOOD, bottom=PASS, width=0.46, color=C_GOOD, zorder=2)
        ax.bar(xi, GREAT, bottom=PASS + GOOD, width=0.46, color=C_GREAT, zorder=2)
        # 实际值细柱
        ax.bar(xi, a, width=0.17, color=ACTUAL_BAR, zorder=4)
        # 目标值短横线
        ax.plot([xi - 0.16, xi + 0.16], [t, t], color=GOLD, lw=2.6, zorder=5,
                solid_capstyle="butt")

    ax.set_yticks([0, 200, 400, 600, 800, 1000, 1200])
    ax.set_yticklabels(["0", "200", "400", "600", "800", "1000", "1200"],
                       fontsize=9.5, color=SUBTEXT)
    ax.set_xticks(x)
    ax.set_xticklabels(GOODS, fontsize=11, color=SUBTEXT)
    clean_axes(ax, ygrid=False, bottom=True)

    # 图例
    labels = [("及格", C_PASS), ("良好", C_GOOD), ("优秀", C_GREAT), ("实际", ACTUAL_BAR), ("目标", GOLD)]
    x0 = 0.03
    for i, (name, color) in enumerate(labels):
        ax.add_patch(Rectangle((x0 + i * 0.115, 1.03), 0.014, 0.026, transform=ax.transAxes,
                               facecolor=color, edgecolor="none", clip_on=False))
        ax.text(x0 + i * 0.115 + 0.020, 1.043, name, transform=ax.transAxes,
                va="center", fontsize=9, color=SUBTEXT)

    titles(
        fig,
        "2022年上半年各商品销量完成情况",
        "防晒整体销量最好，达到856，面霜远超目标，超额完成30%",
        "*注：数据来源于公司销售系统，统计日期截至2022.06.30",
    )
    return save(fig, "25_子弹图")


if __name__ == "__main__":
    print("已生成：", main())
