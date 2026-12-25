# -*- coding: utf-8 -*-
"""图 28　复合柱形图（对应教材「28 复合柱形图」）

要点：每个季度一支「宽而暗」的汇总柱做背景，季度内 3 个月用 3 支「窄而亮」
的柱并排其上，季度总量与月度明细同时呈现。

运行： python charts/chart28_composite_bar.py
输出： outputs/28_复合柱形图.png
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from common.chart_style import (
    BG,
    SUBTEXT,
    TEXT,
    clean_axes,
    mix,
    new_figure,
    save,
    titles,
)

# ------------------------------------------------------------------ 数据（源：工作表「28 复合柱形图」B2:D17）
MONTHS = ["1月", "2月", "3月", "4月", "5月", "6月",
          "7月", "8月", "9月", "10月", "11月", "12月"]
MONTH_VAL = [2354, 1902, 3524, 2698, 2896, 2563,
             3156, 2896, 3621, 2635, 2963, 2789]
QUARTER_TOTAL = [7780, 8157, 9673, 8387]
QUARTER_BASE = ["#3E4FD8", "#F0731A", "#F6A50B", "#A2417B"]


def main() -> pathlib.Path:
    fig = new_figure(9.0, 6.3)
    ax = fig.add_axes([0.075, 0.135, 0.875, 0.615])
    ax.set_xlim(-0.65, len(MONTHS) - 0.35)
    ax.set_ylim(0, 10500)

    for q in range(4):
        center = q * 3 + 1
        # 季度汇总柱（暗色背景）
        ax.bar(center, QUARTER_TOTAL[q], width=2.62,
               color=mix(QUARTER_BASE[q], BG, 0.62), zorder=2)
        ax.text(center, QUARTER_TOTAL[q] + 180, f"{QUARTER_TOTAL[q]}",
                ha="center", va="bottom", fontsize=9.5, color=TEXT)

        # 月度明细柱（亮色）
        for k in range(3):
            i = q * 3 + k
            ax.bar(i, MONTH_VAL[i], width=0.52, color=QUARTER_BASE[q], zorder=3)
            ax.text(i, MONTH_VAL[i] + 160, f"{MONTH_VAL[i]}", ha="center", va="bottom",
                    fontsize=8.2, color=TEXT, zorder=4)

    ax.set_yticks([])
    ax.set_xticks(np.arange(len(MONTHS)))
    ax.set_xticklabels(MONTHS, fontsize=10.5, color=SUBTEXT)
    clean_axes(ax, ygrid=False, bottom=True)
    ax.tick_params(axis="x", pad=12)

    titles(
        fig,
        "2021年各月化妆品销量走势",
        "2021年第三季度销量最多9673，9月单月销量最大3621",
        "*注：数据来源于公司销售系统，统计日期截至2021.12.31",
    )
    return save(fig, "28_复合柱形图")


if __name__ == "__main__":
    print("已生成：", main())
