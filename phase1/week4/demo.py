# ============================================================
# Week 4 Demo：字符串操作、文件读写、异常处理
# 运行方式：python demo.py
# ============================================================

import os
from datetime import datetime

print("=" * 50)
print("  Week 4 Demo：字符串、文件、异常")
print("=" * 50)

# ------------------------------------------------------------
# 1. 字符串常用方法
# ------------------------------------------------------------
print("\n--- 1. 字符串方法 ---")

s = "  Hello, Python World!  "
print(f"原始:       {s!r}")
print(f"strip:      {s.strip()!r}")
print(f"upper:      {s.strip().upper()!r}")
print(f"lower:      {s.strip().lower()!r}")
print(f"replace:    {s.strip().replace('Python', 'Beautiful')!r}")

csv_line = "Alice,25,Engineer,Beijing"
parts = csv_line.split(",")
print(f"\n分割 CSV:   {parts}")
print(f"重新拼接:   {'|'.join(parts)}")

text = "banana"
print(f"\n'{text}'.find('an')    = {text.find('an')}")
print(f"'{text}'.count('an')   = {text.count('an')}")
print(f"'{text}'.startswith('ba') = {text.startswith('ba')}")
print(f"'123'.isdigit()        = {'123'.isdigit()}")

# ------------------------------------------------------------
# 2. f-string 格式化
# ------------------------------------------------------------
print("\n--- 2. f-string 格式化 ---")

name = "Alice"
score = 95.678
amount = 1234567.89

print(f"姓名:     {name}")
print(f"分数:     {score:.2f}")
print(f"金额:     {amount:,.2f} 元")
print(f"百分比:   {0.856:.1%}")
print(f"补零:     {42:05d}")
print(f"左对齐:   {'Python':<12}|")
print(f"右对齐:   {'Python':>12}|")
print(f"居中:     {'Python':^12}|")

# 表格输出
print("\n成绩单:")
students = [("Alice", 95.5), ("Bob", 82.3), ("Carol", 78.9)]
print(f"{'姓名':<10} {'分数':>8} {'等级':>6}")
print("-" * 28)
for sname, sscore in students:
    grade = "A" if sscore >= 90 else "B" if sscore >= 80 else "C"
    print(f"{sname:<10} {sscore:>8.1f} {grade:>6}")

# ------------------------------------------------------------
# 3. 异常处理
# ------------------------------------------------------------
print("\n--- 3. 异常处理 ---")

def safe_divide(a, b):
    """安全除法，演示 try/except/else/finally"""
    try:
        result = a / b
    except ZeroDivisionError:
        print(f"  错误: {a} / {b} → 不能除以零")
        return None
    except TypeError as e:
        print(f"  错误: 类型不匹配 → {e}")
        return None
    else:
        print(f"  成功: {a} / {b} = {result:.4f}")
        return result
    finally:
        pass  # 这里可以做清理工作

safe_divide(10, 3)
safe_divide(10, 0)
safe_divide(10, "2")

# 常见异常演示
print("\n常见异常类型:")
test_cases = [
    ("int('abc')",    lambda: int("abc")),
    ("[][10]",        lambda: [][10]),
    ("{}['key']",     lambda: {}["key"]),
    ("1 + '1'",       lambda: 1 + "1"),
]
for desc, fn in test_cases:
    try:
        fn()
    except Exception as e:
        print(f"  {desc:<20} → {type(e).__name__}: {e}")

# ------------------------------------------------------------
# 4. 文件读写
# ------------------------------------------------------------
print("\n--- 4. 文件读写 ---")

diary_file = "/tmp/python_diary.txt"

def write_diary(entry, filepath=diary_file):
    """写入日记条目"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {entry}\n"
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(line)
    return line.strip()

def read_diary(filepath=diary_file):
    """读取所有日记"""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        return []

def clear_diary(filepath=diary_file):
    """清空日记文件"""
    if os.path.exists(filepath):
        os.remove(filepath)

# 演示日记本
clear_diary()  # 清空旧数据

entries = [
    "今天学习了 Python 字符串操作，感觉很有收获！",
    "完成了文件读写练习，with 语句真的很方便。",
    "异常处理让程序更健壮，try/except 是好习惯。",
]

print("写入日记:")
for entry in entries:
    line = write_diary(entry)
    print(f"  ✓ {line[:50]}...")

print("\n读取日记:")
lines = read_diary()
print(f"  共 {len(lines)} 条记录")
for i, line in enumerate(lines, 1):
    print(f"  {i}. {line.strip()}")

# 统计文件信息
size = os.path.getsize(diary_file)
print(f"\n文件大小: {size} 字节")

# ------------------------------------------------------------
# 5. 综合小程序：日记本（完整版）
# ------------------------------------------------------------
print("\n--- 5. 日记本小程序（演示模式）---")

DIARY_PATH = "/tmp/demo_diary.txt"

def diary_app_demo():
    """日记本演示（非交互式）"""
    # 清空旧文件
    if os.path.exists(DIARY_PATH):
        os.remove(DIARY_PATH)

    operations = [
        ("write", "第一天：开始学习 Python，Hello World！"),
        ("write", "第二天：掌握了变量和数据类型。"),
        ("write", "第三天：学会了循环和函数，写了猜数字游戏。"),
        ("write", "第四天：数据结构真有趣，list/dict/set 各有用途。"),
        ("write", "第五天：字符串、文件、异常，第一阶段完成！"),
        ("read",  None),
        ("search", "Python"),
    ]

    for op, data in operations:
        if op == "write":
            ts = datetime.now().strftime("%Y-%m-%d")
            with open(DIARY_PATH, "a", encoding="utf-8") as f:
                f.write(f"[{ts}] {data}\n")
            print(f"  [写入] {data[:40]}")

        elif op == "read":
            print("\n  [读取所有日记]")
            try:
                with open(DIARY_PATH, "r", encoding="utf-8") as f:
                    for i, line in enumerate(f, 1):
                        print(f"    {i}. {line.strip()}")
            except FileNotFoundError:
                print("  日记本是空的。")

        elif op == "search":
            print(f"\n  [搜索关键词: '{data}']")
            try:
                with open(DIARY_PATH, "r", encoding="utf-8") as f:
                    results = [l.strip() for l in f if data in l]
                print(f"  找到 {len(results)} 条:")
                for r in results:
                    print(f"    → {r}")
            except FileNotFoundError:
                print("  文件不存在。")

diary_app_demo()

print("\n" + "=" * 50)
print("  Week 4 Demo 运行完毕！")
print("  恭喜完成 Python 第一阶段学习！")
print("=" * 50)
