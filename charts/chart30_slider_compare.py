# -*- coding: utf-8 -*-
"""图 30　对比滑珠图（对应教材「30 对比滑珠图」）

要点：在图 29 的滑珠上再叠一颗「去年」的灰珠，双珠同轨，
一眼看出今年相对去年是前进还是后退；顶部两珠色块即图例。

运行： python charts/chart30_slider_compare.py
输出： outputs/30_对比滑珠图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    BG,
    MUTED,
    SUBTEXT,
    TEXT,
    TRACK,
    new_figure,
    pct,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「30 对比滑珠图」B3:S8）
REGION = ["华东", "西北", "东北", "华北", "华南"]
R2022 = [0.35, 0.51, 0.62, 0.74, 0.86]
R2021 = [0.45, 0.39, 0.53, 0.69, 0.92]

BAR_C = "#0E86D0"
LAST_C = "#C9CBE0"


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.135, 0.115, 0.80, 0.585])
    ax.set_xlim(-0.30, 1.10)
    ax.set_ylim(-0.70, len(REGION) - 0.20)
    ax.axis("off")

    for y, (name, a, b) in enumerate(zip(REGION, R2022, R2021)):
        ax.plot([0, 1], [y, y], lw=15, color=TRACK, solid_capstyle="round", zorder=2)
        ax.plot([0, a], [y, y], lw=15, color=BAR_C, solid_capstyle="round", zorder=3)
        ax.scatter([b], [y], s=190, facecolor=LAST_C, edgecolor=BG, linewidth=1.4, zorder=4)
        ax.scatter([a], [y], s=190, facecolor=BAR_C, edgecolor=TEXT, linewidth=1.8, zorder=5)
        ax.text(a, y + 0.30, pct(a, 0), ha="center", va="bottom", fontsize=9, color=TEXT)
        ax.text(-0.035, y, name, ha="right", va="center", fontsize=11, color=SUBTEXT)

    # 图例
    ax.scatter([0.02], [len(REGION) - 0.02], s=150, facecolor=BAR_C, edgecolor=TEXT,
               linewidth=1.6, clip_on=False)
    ax.text(0.06, len(REGION) - 0.02, "2022完成率", va="center", fontsize=9.5, color=SUBTEXT)
    ax.scatter([0.30], [len(REGION) - 0.02], s=150, facecolor=LAST_C, edgecolor=BG,
               linewidth=1.4, clip_on=False)
    ax.text(0.34, len(REGION) - 0.02, "2021完成率", va="center", fontsize=9.5, color=SUBTEXT)

    titles(
        fig,
        "2022年上半年销量目标达成率同比去年情况",
        "华南完成率最高达到86%，华东最低35%，其中华南和华东不及2021年",
        "*注：数据来源于公司销售系统，统计日期截至2022.06.30",
    )
    return save(fig, "30_对比滑珠图")


if __name__ == "__main__":
    print("已生成：", main())
