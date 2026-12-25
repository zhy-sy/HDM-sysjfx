# -*- coding: utf-8 -*-
"""图 08　数值百分比（对应教材「8 数值百分比」）

要点：每行由「深蓝实值 + 浅蓝占位 + 深红同比块」三段组成，
实值长度代表销量高低，最右侧红块统一宽度、只承载同比百分比，
既比较绝对量又展示增减。

运行： python charts/chart08_value_percent.py
输出： outputs/08_数值百分比.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    DEEP_BLUE,
    DEEP_RED,
    PALE_BLUE,
    SUBTEXT,
    TEXT,
    new_figure,
    pct,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「8 数值百分比」B2:F8）
REGION = ["华北", "华南", "东北", "西北", "西南", "华东"]
SALES = [4321, 1946, 1536, 1872, 1369, 2109]
BLANK = [0, 2375, 2785, 2449, 2952, 2212]
YOY = [-0.136, -0.208, -0.093, -0.159, -0.179, -0.058]

TOTAL = 4321      # 占位与实值之和（各区域口径一致）
RED_W = 760       # 同比色块的固定宽度


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.115, 0.135, 0.845, 0.645])
    ax.set_xlim(0, TOTAL + RED_W + 60)
    ax.set_ylim(-0.6, len(REGION) - 0.4)
    ax.axis("off")

    for i, (name, s, b, yoy) in enumerate(zip(REGION, SALES, BLANK, YOY)):
        y = len(REGION) - 1 - i          # 华东显示在最上方
        ax.barh(y, s, height=0.52, color=DEEP_BLUE, zorder=3)
        ax.barh(y, b, left=s, height=0.52, color=PALE_BLUE, zorder=3)
        ax.barh(y, RED_W, left=TOTAL, height=0.52, color=DEEP_RED, zorder=3)

        ax.text(s / 2, y, f"{s}", ha="center", va="center", fontsize=10, color=TEXT, zorder=5)
        ax.text(TOTAL + RED_W / 2, y, pct(yoy, signed=True), ha="center", va="center",
                fontsize=10, color=TEXT, zorder=5)
        ax.text(-60, y, name, ha="right", va="center", fontsize=11, color=SUBTEXT)

    titles(
        fig,
        "2021年各区域销量及同比情况",
        "各区域商品销量同比去年均有下降，其中华南下降最多，同比下降20.8%",
        "*注：数据来源于公司销售系统，统计日期截至2022.01.01",
        x=0.035,
    )
    return save(fig, "08_数值百分比")


if __name__ == "__main__":
    print("已生成：", main())
