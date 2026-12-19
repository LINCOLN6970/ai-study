# count_faults.py
# 第 1 周练习：读取维修工单 CSV，统计故障类型出现的次数。
# 只用 Python 自带的标准库，不需要安装任何东西。
#
# 运行方法（在终端里，先进入 ~/ai-study 文件夹）：
#   python3 count_faults.py                  # 默认读取同一文件夹里的 work_orders_sample.csv
#   python3 count_faults.py 其他文件.csv      # 也可以指定别的 CSV 文件

import csv                       # 读写 CSV 文件
import sys                       # 读取命令行参数 sys.argv
from collections import Counter  # Counter：专门用来"数数"的字典
from pathlib import Path         # Path：方便地处理文件路径


def read_work_orders(csv_path):
    """读取 CSV 文件，返回一个列表，列表里每一项是一行工单（字典）。"""
    rows = []
    # newline="" 是 csv 模块推荐的写法；encoding="utf-8" 保证中文等字符不出错
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)  # DictReader 会把第一行表头当作字典的键
        for row in reader:
            # 去掉每个值前后多余的空格，比如 " Fountain " 变成 "Fountain"
            clean_row = {}
            for key, value in row.items():
                clean_row[key.strip()] = (value or "").strip()
            rows.append(clean_row)
    return rows


def print_counts(title, counter, limit=None, output_file=None):
    """把一个 Counter 按次数从高到低打印或写入文件。

    参数：
        title: 标题
        counter: Counter 对象
        limit: 只显示前几名（None 表示全部）
        output_file: 文件对象（None 表示打印到屏幕）
    """
    if output_file is None:
        print()
        print(f"== {title} ==")
        for name, count in counter.most_common(limit):
            print(f"{count:3d}  {name}")
    else:
        output_file.write("\n")
        output_file.write(f"== {title} ==\n")
        for name, count in counter.most_common(limit):
            output_file.write(f"{count:3d}  {name}\n")


def main():
    # 第 1 步：决定要读哪个文件
    # sys.argv[0] 是脚本自己的名字；如果有 sys.argv[1]，就是用户给的 CSV 路径
    if len(sys.argv) > 1:
        csv_path = Path(sys.argv[1])
    else:
        # __file__ 是这个脚本的位置；.parent 是它所在的文件夹
        csv_path = Path(__file__).parent / "work_orders_sample.csv"

    if not csv_path.exists():
        print(f"找不到文件：{csv_path}")
        sys.exit(1)  # 用非 0 的数字退出，表示出错了

    # 第 2 步：读取所有工单
    rows = read_work_orders(csv_path)
    print(f"Read {len(rows)} work orders from {csv_path.name}")

    # 第 3 步：用 Counter 数数
    by_fault = Counter()      # 按故障类型
    by_equipment = Counter()  # 按设备
    by_pair = Counter()       # 按"设备 / 故障类型"组合
    by_part = Counter()       # 按零件统计

    for row in rows:
        equipment = row["equipment"]
        fault = row["fault_type"]
        by_fault[fault] += 1          # 这个故障类型的次数加 1
        by_equipment[equipment] += 1
        by_pair[f"{equipment} / {fault}"] += 1
        part = row["part"]  # 假设 CSV 里有一列叫 "part"
        by_part[part] += 1  # 这个零件的次数加 1

    # 第 4 步：打开输出文件，并把结果写入
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(f"Read {len(rows)} work orders from {csv_path.name}\n")
        print_counts("By fault_type", by_fault, output_file=f)
        print_counts("By equipment", by_equipment, output_file=f)
        print_counts("By equipment / fault_type", by_pair, output_file=f)
        print_counts("By part", by_part, output_file=f)
        print_counts("By part (top 3)", by_part, limit=3, output_file=f)
        print_counts("By fault_type (top 5)", by_fault, limit=5, output_file=f)



# 只有直接运行这个文件时才执行 main()；
# 如果别的文件 import 它，就不会自动运行。
if __name__ == "__main__":
    main()


# ------------------------------------------------------------
# 周六练习（自己动手改代码试试，每做完一个就运行一次看看结果）
# ------------------------------------------------------------
# 练习 1：按零件统计
#   仿照 by_fault，新建一个 by_part = Counter()，
#   在 for 循环里用 row["part"] 计数，最后用 print_counts 打印。
#
# 练习 2：每种故障类型的平均维修时间
#   row["minutes"] 读出来是字符串（比如 "75"），要用 int(row["minutes"]) 转成整数。
#   提示：用两个 Counter，一个累加总分钟数 total_minutes[fault] += 分钟，
#   一个记次数 by_fault；平均值 = total_minutes[fault] / by_fault[fault]。
#
# 练习 3：只看一种设备
#   在 for 循环开头加一句：
#       if row["equipment"] != "Fountain":
#           continue
#   continue 的意思是"跳过这一行，直接看下一行"。
#   运行后看看只剩 Fountain 的统计是什么样子。
#
# 练习 4：把故障类型统计写到 fault_counts.csv
#   用 open("fault_counts.csv", "w", newline="", encoding="utf-8") 打开文件，
#   writer = csv.writer(f)，先 writer.writerow(["fault_type", "count"]) 写表头，
#   再用 for 循环把 by_fault.most_common() 里的每一项写进去。
#   写完用 VS Code 打开 fault_counts.csv 检查一下。
