# -*- coding: utf-8 -*-
"""
01_load.py  第一步：加载原始数据
- 检查 data/raw/UserBehavior.csv 是否存在
- 原始文件没有表头，手动加上列名
- 把 Unix 时间戳转成 datetime
- 存一份干净的中间文件，供后续脚本使用
"""
import sys
import numpy as np
import pandas as pd
from common import RAW_CSV, RAW_COLUMNS, DATA_CLEAN, BEHAVIOR_LABELS

# 抽样比例：原始数据约 1 亿条，随机抽 1% 约 100 万行，足够分析且跑得快
SAMPLE_RATIO = 0.01
RANDOM_SEED = 42


def main():
    if not RAW_CSV.exists():
        print("=" * 60)
        print(f"[错误] 找不到原始数据文件：{RAW_CSV}")
        print("请先到 https://tianchi.aliyun.com/dataset/649 下载")
        print("       UserBehavior.csv，并放到 data/raw/ 目录下")
        print("=" * 60)
        sys.exit(1)

    print(f"[1/3] 正在读取原始数据（3.6GB，随机抽 {SAMPLE_RATIO*100:.0f}%，约1-2分钟）...")
    # 随机抽样：固定随机种子 42，论文里可复现
    np.random.seed(RANDOM_SEED)
    def _skip(i):
        return i > 0 and np.random.rand() > SAMPLE_RATIO
    df = pd.read_csv(
        RAW_CSV,
        header=None,
        names=RAW_COLUMNS,
        dtype={"user_id": "int64", "item_id": "int64",
               "category_id": "int64", "behavior_type": "str",
               "timestamp": "int64"},
        skiprows=_skip,
    )
    print(f"      抽样后得到 {len(df):,} 行（random_seed={RANDOM_SEED}）")

    print("[2/3] 时间戳转换中...")
    # timestamp 是秒级 Unix 时间戳
    df["datetime"] = pd.to_datetime(df["timestamp"], unit="s", errors="coerce")
    df["date"] = df["datetime"].dt.date
    df["hour"] = df["datetime"].dt.hour

    print("[3/3] 数据概况：")
    print(f"  总行数        : {len(df):,}")
    print(f"  独立用户数    : {df['user_id'].nunique():,}")
    print(f"  独立商品数    : {df['item_id'].nunique():,}")
    print(f"  独立类目数    : {df['category_id'].nunique():,}")
    print(f"  行为类型分布  : {df['behavior_type'].value_counts().to_dict()}")
    print(f"  时间范围      : {df['datetime'].min()} ~ {df['datetime'].max()}")

    out = DATA_CLEAN / "01_loaded.csv"
    df.to_csv(out, index=False, encoding="utf-8-sig")
    print(f"  已保存中间文件 -> {out}")


if __name__ == "__main__":
    main()
