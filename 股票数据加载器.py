# -*- coding: utf-8 -*-
"""
Created on Sat Apr 18 21:46:06 2026

@author: GWD
"""
import csv

class StockDataLoader:
    def __init__(self, file_path):
        """接收文件路径，存起来备用"""
        self.file_path = file_path
        self.data = []          # 用来存所有行（每行是一个字典）
        self.headers = []       # 存列名

    def load_csv(self):
        """读取 CSV 文件，如果文件不存在就捕获异常"""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.headers = reader.fieldnames   # 拿到列名
                self.data = list(reader)           # 把所有行转成列表
            print(f"成功加载 {len(self.data)} 行数据")
        except FileNotFoundError:
            print(f"错误：文件 '{self.file_path}' 不存在，请检查路径")

    def get_column_average(self, column_name):
        """计算某列的平均值（假设列内容是数字）"""
        if not self.data:
            print("请先调用 load_csv() 加载数据")
            return None
        try:
            total = 0
            count = 0
            for row in self.data:
                # 把字符串转成浮点数
                val = float(row[column_name])
                total += val
                count += 1
            if count == 0:
                return 0
            return total / count
        except KeyError:
            print(f"错误：列 '{column_name}' 不存在，可用的列有：{self.headers}")
            return None
        except ValueError:
            print(f"错误：列 '{column_name}' 包含非数字数据")
            return None



# 正确用法
loader = StockDataLoader("stock.csv")
loader.load_csv()                      # 输出：成功加载 3 行数据
avg_price = loader.get_column_average("收盘价")
print(f"价格列平均值：{avg_price}")     # 输出：价格列平均值：206.1

# 错误用法1：文件不存在
bad_loader = StockDataLoader("missing.csv")
bad_loader.load_csv()                  # 输出：错误：文件 'missing.csv' 不存在

# 错误用法2：列名写错
avg_volume = loader.get_column_average("成交额")  # 输出：错误：列 '成交额' 不存在...
