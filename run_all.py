# -*- coding: utf-8 -*-
"""
run_all.py  一键复现入口
按顺序执行：加载 -> 清洗 -> 分析 -> 出图
大屏请单独运行：streamlit run scripts/05_dashboard.py
"""
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent / "scripts"
STEPS = ["01_load.py", "02_clean.py", "03_analysis.py", "04_visuals.py"]

if __name__ == "__main__":
    for s in STEPS:
        print("\n" + "=" * 60)
        print(f">>> 正在运行 {s}")
        print("=" * 60)
        r = subprocess.run([sys.executable, str(SCRIPTS / s)])
        if r.returncode != 0:
            print(f"[失败] {s} 运行出错，请往上看报错信息")
            sys.exit(1)
    print("\n全部完成！图表在 outputs/figures/，结果表在 outputs/tables/")
    print("启动大屏：streamlit run scripts/05_dashboard.py")
