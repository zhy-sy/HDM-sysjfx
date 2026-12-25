# -*- coding: utf-8 -*-
"""图 29　滑珠图（对应教材「29 滑珠图」）

要点：一条灰色「跑道」表示 0~100%，蓝色进度条顶端的白色描边圆珠就是当前值，
值标签放在珠左侧，读起来像「进度条 + 游标」。

运行： python charts/chart29_slider_dot.py
输出： outputs/29_滑珠图.png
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

# ------------------------------------------------------------------ 数据（源：工作表「29 滑珠图」B2:E7）
REGION = ["华东", "西北", "东北", "华北", "华南"]
RATE = [0.35, 0.51, 0.62, 0.74, 0.86]

BAR_C = "#0E86D0"


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.135, 0.115, 0.80, 0.60])
    ax.set_xlim(-0.30, 1.10)
    ax.set_ylim(-0.65, len(REGION) - 0.35)
    ax.axis("off")

    for y, (name, v) in enumerate(zip(REGION, RATE)):
        ax.plot([0, 1], [y, y], lw=17, color=TRACK, solid_capstyle="round", zorder=2)
        ax.plot([0, v], [y, y], lw=17, color=BAR_C, solid_capstyle="round", zorder=3)
        ax.scatter([v], [y], s=210, facecolor=BAR_C, edgecolor=TEXT, linewidth=1.8, zorder=5)
        ax.text(v - 0.035, y, pct(v, 0), ha="right", va="center", fontsize=9.5,
                color=TEXT, zorder=6)
        ax.text(-0.035, y, name, ha="right", va="center", fontsize=11, color=SUBTEXT)

    titles(
        fig,
        "2022年上半年产品销量目标达成率情况",
        "华南完成率最高达到86%，华东最低35%",
        "*注：数据来源于公司销售系统，统计日期截至2022.06.30",
    )
    return save(fig, "29_滑珠图")


if __name__ == "__main__":
    print("已生成：", main())
