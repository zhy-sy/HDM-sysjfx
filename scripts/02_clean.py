# -*- coding: utf-8 -*-
"""
02_clean.py  第二步：数据清洗与治理
处理内容：
  1) 缺失值：datetime 解析失败的行直接删除
  2) 重复值：完全重复的行删除
  3) 异常值：时间不在 2017-11-25 ~ 2017-12-03 的删除；
            behavior_type 不在 {pv,fav,cart,buy} 的删除
  4) 类型统一：date / hour 已在 01 步生成
最后导出 user_behavior_clean.csv，并输出一份清洗报告。
"""
import pandas as pd
from common import DATA_CLEAN, TAB_DIR, BEHAVIOR_LABELS


def main():
    src = DATA_CLEAN / "01_loaded.csv"
    if not src.exists():
        raise FileNotFoundError("请先运行 01_load.py")

    print("[清洗] 读取中间文件 ...")
    df = pd.read_csv(src, parse_dates=["datetime"])

    report = []
    n0 = len(df)
    report.append(("原始行数", n0))

    # 1) 缺失值：datetime 为空的行
    df = df.dropna(subset=["datetime"])
    report.append(("删除datetime缺失行", n0 - len(df)))

    # 2) 重复值
    before = len(df)
    df = df.drop_duplicates()
    report.append(("删除完全重复行", before - len(df)))

    # 3a) 异常行为类型
    before = len(df)
    valid_types = set(BEHAVIOR_LABELS.keys())
    df = df[df["behavior_type"].isin(valid_types)]
    report.append(("删除非法行为类型行", before - len(df)))

    # 3b) 异常时间：只保留 2017-11-25 ~ 2017-12-03
    before = len(df)
    t_start = pd.Timestamp("2017-11-25")
    t_end = pd.Timestamp("2017-12-04")  # 开区间
    df = df[(df["datetime"] >= t_start) & (df["datetime"] < t_end)]
    report.append(("删除时间越界行", before - len(df)))

    # 排序
    df = df.sort_values("datetime").reset_index(drop=True)

    report.append(("清洗后最终行数", len(df)))
    report.append(("最终独立用户数", df["user_id"].nunique()))

    # 导出
    out = DATA_CLEAN / "user_behavior_clean.csv"
    df.to_csv(out, index=False, encoding="utf-8-sig")
    print(f"[清洗] 最终数据已保存 -> {out}  共 {len(df):,} 行")

    # 清洗报告
    rep = pd.DataFrame(report, columns=["项目", "数量"])
    rep.to_csv(TAB_DIR / "clean_report.csv", index=False, encoding="utf-8-sig")
    print("[清洗] 清洗报告已保存 -> outputs/tables/clean_report.csv")
    print(rep.to_string(index=False))


if __name__ == "__main__":
    main()
