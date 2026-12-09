"""
目标：27 个文件 → 一张表 → 存到硬盘。
之前 02 只是验证“拼得对不对”，结果是存在内存里、跑完就没了。
这一步要真的产出一个文件——项目从这里开始有“成果”了。

五步
1. 拿到所有 .csv（把 02 里的 [:3] 去掉）
2. 读 + 拼（还是 pd.concat(..., ignore_index=True)）
3. 打印三样：
27 个文件行数之和: 701234
合并后行数:      701234
列数:            16
4. 存成 data\all_raw.csv
5. 再读回来一次，确认行数一样（这一步叫“验证落盘”，很关键）
"""

from pathlib import Path
import pandas as pd

HERE = Path(__file__).parent.parent / 'data' / 'ghcn'
csv_files = sorted(p for p in HERE.iterdir() if p.suffix == '.csv')
tables = [pd.read_csv(f) for f in csv_files]
big = pd.concat(tables, ignore_index=True)

