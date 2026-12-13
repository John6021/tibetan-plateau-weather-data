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
OUT = Path(__file__).parent.parent / 'data' / 'all_raw.csv'
csv_files = sorted(p for p in HERE.iterdir() if p.suffix == '.csv')
tables = [pd.read_csv(f) for f in csv_files]
big = pd.concat(tables, ignore_index=True)
length = len(csv_files)
total = sum(df.shape[0] for df in tables)

print(f'{length} 个文件行数之和: {total}')
print(f'合并后行数:      {big.shape[0]}')
print(f'列数:            {big.shape[1]}')

before = big.shape[0]

# // index(索引) index=False就是不写入行索引(0,1,2...)，与原始格式一致
# // encoding='utf-8-sig'是指用带BOM(开头多三个不可见字节)的UTF-8编码，防止乱码
big.to_csv(OUT, index=False, encoding='utf-8-sig')
check = pd.read_csv(OUT)
after = check.shape[0]

print(f'保存前文件行数：{before}')
print(f'保存后文件行数：{after}')

if before == after:
    print('行数一致，落盘验证通过！')
else:
    print('行数不一致！')
