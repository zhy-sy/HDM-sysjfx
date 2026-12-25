# -*- coding: utf-8 -*-
"""图 01　渐变柱形图（对应教材「1 渐变柱形图」）

要点：柱体自下而上由深蓝 #0070C0 渐变到亮青 #00B0F0，
柱顶标注数值，横向虚线网格，深色底 + 大标题 + 脚注。

运行： python charts/chart01_gradient_bar.py
输出： outputs/01_渐变柱形图.png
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
    SUBTEXT,
    TEXT,
    clean_axes,
    gradient_bar,
    new_figure,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「1 渐变柱形图」B2:C8）
REGION = ["华北", "华南", "东北", "西北", "西南", "华东"]
SALES = [2354, 1902, 3524, 2698, 2896, 2563]


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.095, 0.145, 0.865, 0.635])

    x = np.arange(len(REGION))
    for xi, v in zip(x, SALES):
        gradient_bar(ax, xi, v, 0.30, BLUE, CYAN)
        ax.text(xi, v + 90, f"{v}", ha="center", va="bottom", fontsize=10, color=TEXT)

    ax.set_xlim(-0.6, len(REGION) - 0.4)
    ax.set_ylim(0, 4000)
    ax.set_yticks([0, 1000, 2000, 3000, 4000])
    ax.set_yticklabels(["0", "1000", "2000", "3000", "4000"], fontsize=10, color=SUBTEXT)
    ax.set_xticks(x)
    ax.set_xticklabels(REGION, fontsize=11, color=SUBTEXT)
    clean_axes(ax, ygrid=True, bottom=True)

    titles(
        fig,
        "3月各区域销量分布",
        "东北销量最多占比总销量的22%，华南销量最低",
        "*注：数据来源于公司销售系统，统计日期截至2022.03.31",
    )
    return save(fig, "01_渐变柱形图")


if __name__ == "__main__":
    print("已生成：", main())
