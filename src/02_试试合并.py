# // 前 3 个文件被 read_csv 读了两次，重写
# import pandas as pd
# from pathlib import Path
#
# HERE = Path(__file__).parent.parent / 'data' / 'ghcn'
# csv_files = sorted(p for p in HERE.iterdir() if p.suffix == '.csv')
# file1 = pd.read_csv(csv_files[0])
# file2 = pd.read_csv(csv_files[1])
# file3 = pd.read_csv(csv_files[2])
# tables = [pd.read_csv(f) for f in csv_files[:3]]
# big = pd.concat(tables, ignore_index=True)
#
# print(f'文件1：{file1.shape[0]}行')
# print(f'文件2：{file2.shape[0]}行')
# print(f'文件3：{file3.shape[0]}行')
# print(f'—> 三个加起来: {file1.shape[0] + file2.shape[0] + file3.shape[0]}')
# print(f'—> 拼起来之后: {big.shape[0]}    ← 相等就是对的')

from pathlib import Path
import pandas as pd

HERE = Path(__file__).parent.parent / 'data' / 'ghcn'
csv_files = sorted(p for p in HERE.iterdir() if p.suffix == '.csv')
tables = [pd.read_csv(f) for f in csv_files[:3]]
big = pd.concat(tables, ignore_index=True)

for i, df in enumerate(tables, start=1):
    print(f'文件{i}：{df.shape[0]}行')

total = sum(df.shape[0] for df in tables)

print(f'—> 三个加起来: {total}')
print(f'—> 拼起来之后: {big.shape[0]}    ← 相等就是对的')