"""
成品：跑完之后屏幕上应该长这样

data / ghcn 里有 16 个 .csv 文件
正在看：CHM00055228.csv

行数：27204    列数：16

列名：
STATION, DATE, LATITUDE, LONGITUDE, ELEVATION, NAME, PRCP, ...

前 3 行：
      STATION        DATE  ...  SNWD
0  CHM00055228  1962-01-04  ...   NaN
1  CHM00055228  1962-01-09  ...   NaN
2  CHM00055228  1962-05-04  ...   NaN

六件事，按顺序做
1	找到 data / ghcn 文件夹，数出里面有多少个 .csv 文件，打印出来
2	用户从里面挑一个文件（给出一共有多少组数据，然后用户选一组查看）
3	打印「正在看：文件名」
4	用 pandas 把这个文件读进来
5	打印行数、列数；再打印所有列名
6	打印前 3 行
别做多余的事：不要处理全部 16 个文件，不要合并，不要清洗。
"""

from pathlib import Path
import pandas as pd

HERE = Path(__file__).parent.parent / 'data' / 'ghcn'

# // HERE.iterdir()的iter(迭代)、dir(directory目录），
# // 也就是把目录下的东西一个个列出来，注意只列一层。suffix(后缀)
csv_files = sorted(p for p in HERE.iterdir() if p.suffix == '.csv')
length = len(csv_files)

print(f'data / ghcn 里有 {length} 个 .csv 文件')
for idx, file in enumerate(csv_files, start=1):
    print(f'{idx}. {file.name}')

while True:
    try:
        num = int(input(f'请输入您想查看的文件序号（1到{length}): '))
    except ValueError:
        print('输入内容非法！')
        continue

    if 1 <= num <= length:
        break
    else:
        print('请输入正确的序号！')
        continue

# // num 在 break 前必已赋值，PyCharm 的“num可能未定义”是静态分析局限
file = csv_files[num - 1]
print(f'正在看：{file.name}\n')

# // pd.read_csv()是一种专门读csv文件的函数，形式是Dataframe，类似二维表格
df = pd.read_csv(file)

print(f'行数：{df.shape[0]}    列数：{df.shape[1]}\n')
print('列名：')
print(', '.join(df.columns))
print('前三行：')
print(df.head(3))
