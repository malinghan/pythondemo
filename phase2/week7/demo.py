"""
Week 7 Demo — 模块与标准库
涵盖：os, datetime, json, re, collections, pathlib
以及综合小项目：项目信息扫描器
"""

import os
import sys
import json
import re
from datetime import datetime, date, timedelta
from collections import Counter, defaultdict, namedtuple
from pathlib import Path

SEP = "=" * 55


# ─────────────────────────────────────────────
# 1. os 模块
# ─────────────────────────────────────────────
print(SEP)
print("【1】os 模块 — 文件系统操作")
print(SEP)

cwd = os.getcwd()
print(f"当前工作目录：{cwd}")

entries = os.listdir(".")
print(f"当前目录共有 {len(entries)} 个条目")

joined = os.path.join("phase2", "week7", "demo.py")
print(f"路径拼接示例：{joined}")

print(f"当前目录是否存在：{os.path.exists('.')}")
print(f"demo.py 是否是文件：{os.path.isfile(__file__)}")
print(f"当前目录是否是目录：{os.path.isdir('.')}")


# ─────────────────────────────────────────────
# 2. datetime 模块
# ─────────────────────────────────────────────
print()
print(SEP)
print("【2】datetime 模块 — 日期与时间")
print(SEP)

now = datetime.now()
today = date.today()

print(f"当前日期时间：{now.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"今天日期：{today}")

# 时间运算
tomorrow = today + timedelta(days=1)
next_week = today + timedelta(weeks=1)
print(f"明天：{tomorrow}")
print(f"下周同一天：{next_week}")

# 距离年底还有多少天
year_end = date(today.year, 12, 31)
days_left = (year_end - today).days
print(f"距今年年底还有 {days_left} 天")

# 字符串解析
dt_str = "2024-08-01 09:00:00"
dt_parsed = datetime.strptime(dt_str, "%Y-%m-%d %H:%M:%S")
print(f"解析字符串 '{dt_str}' → {dt_parsed}")


# ─────────────────────────────────────────────
# 3. json 模块
# ─────────────────────────────────────────────
print()
print(SEP)
print("【3】json 模块 — 序列化与反序列化")
print(SEP)

student = {
    "姓名": "张三",
    "年龄": 22,
    "成绩": [88, 92, 79],
    "已毕业": False,
}

# Python 对象 → JSON 字符串
json_str = json.dumps(student, ensure_ascii=False, indent=2)
print("序列化为 JSON 字符串：")
print(json_str)

# JSON 字符串 → Python 对象
restored = json.loads(json_str)
print(f"\n反序列化后姓名：{restored['姓名']}，平均成绩：{sum(restored['成绩'])/len(restored['成绩']):.1f}")

# 写入临时文件再读回
tmp_path = Path(__file__).parent / "_tmp_student.json"
with open(tmp_path, "w", encoding="utf-8") as f:
    json.dump(student, f, ensure_ascii=False, indent=2)
with open(tmp_path, "r", encoding="utf-8") as f:
    from_file = json.load(f)
print(f"从文件读取：{from_file['姓名']} 的成绩列表 = {from_file['成绩']}")
tmp_path.unlink()  # 清理临时文件


# ─────────────────────────────────────────────
# 4. re 模块
# ─────────────────────────────────────────────
print()
print(SEP)
print("【4】re 模块 — 正则表达式")
print(SEP)

text = "请联系我们：support@example.com 或 admin@company.org，电话：138-0013-8000 或 021-12345678"

# findall — 提取所有邮箱
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
print(f"找到的邮箱：{emails}")

# findall — 提取电话号码
phones = re.findall(r"\d{3,4}-\d{4,8}", text)
print(f"找到的电话：{phones}")

# search — 找第一个邮箱
m = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
if m:
    print(f"第一个邮箱：{m.group()}，位置：{m.start()}-{m.end()}")

# sub — 脱敏替换
masked = re.sub(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", "***@***.***", text)
print(f"邮箱脱敏后：{masked}")


# ─────────────────────────────────────────────
# 5. collections 模块
# ─────────────────────────────────────────────
print()
print(SEP)
print("【5】collections 模块 — 高级容器")
print(SEP)

# Counter — 词频统计
sentence = "the quick brown fox jumps over the lazy dog the fox"
word_count = Counter(sentence.split())
print(f"词频统计：{dict(word_count)}")
print(f"出现最多的 3 个词：{word_count.most_common(3)}")

# defaultdict — 按类别分组
students = [
    ("Alice", "数学"), ("Bob", "英语"), ("Carol", "数学"),
    ("Dave", "英语"), ("Eve", "物理"),
]
groups = defaultdict(list)
for name, subject in students:
    groups[subject].append(name)
print(f"\n按科目分组：")
for subject, names in groups.items():
    print(f"  {subject}：{names}")

# namedtuple — 具名元组
Point = namedtuple("Point", ["x", "y"])
p1 = Point(3, 4)
p2 = Point(0, 0)
distance = ((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2) ** 0.5
print(f"\n点 {p1} 到原点 {p2} 的距离：{distance:.2f}")


# ─────────────────────────────────────────────
# 6. pathlib 模块
# ─────────────────────────────────────────────
print()
print(SEP)
print("【6】pathlib 模块 — 现代路径操作")
print(SEP)

current = Path(__file__).parent
print(f"当前脚本所在目录：{current}")
print(f"脚本文件名：{Path(__file__).name}")
print(f"脚本文件名（无扩展名）：{Path(__file__).stem}")
print(f"扩展名：{Path(__file__).suffix}")
print(f"父目录：{Path(__file__).parent.name}")

# 列出当前目录下所有 .py 文件
py_files = list(current.glob("*.py"))
print(f"\n当前目录下的 .py 文件：")
for f in py_files:
    size = f.stat().st_size
    print(f"  {f.name}  ({size} 字节)")

# 路径拼接
config_path = current / "config" / "settings.json"
print(f"\n路径拼接示例：{config_path}")
print(f"该路径是否存在：{config_path.exists()}")


# ─────────────────────────────────────────────
# 综合 Demo：项目信息扫描器
# ─────────────────────────────────────────────
print()
print(SEP)
print("【综合】项目信息扫描器")
print(SEP)

def scan_project(root: Path) -> dict:
    """扫描指定目录，统计文件信息，返回 JSON 可序列化的字典。"""
    stats = {
        "扫描目录": str(root.resolve()),
        "扫描时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "文件总数": 0,
        "目录总数": 0,
        "各类型文件数": {},
        "最大文件": None,
        "总大小(字节)": 0,
    }

    ext_counter = Counter()
    max_size = 0
    max_file = None

    for item in root.rglob("*"):
        # 跳过隐藏文件和 __pycache__
        if any(part.startswith(".") or part == "__pycache__" for part in item.parts):
            continue
        if item.is_dir():
            stats["目录总数"] += 1
        elif item.is_file():
            stats["文件总数"] += 1
            size = item.stat().st_size
            stats["总大小(字节)"] += size
            ext = item.suffix.lower() if item.suffix else "(无扩展名)"
            ext_counter[ext] += 1
            if size > max_size:
                max_size = size
                max_file = str(item.relative_to(root))

    stats["各类型文件数"] = dict(ext_counter.most_common())
    if max_file:
        stats["最大文件"] = {"路径": max_file, "大小(字节)": max_size}

    return stats

# 扫描 phase2 目录（或当前脚本所在目录的上两级）
scan_root = Path(__file__).parent.parent  # phase2/
if not scan_root.exists():
    scan_root = Path(__file__).parent

result = scan_project(scan_root)
print(f"扫描目录：{result['扫描目录']}")
print(f"扫描时间：{result['扫描时间']}")
print(f"文件总数：{result['文件总数']}，目录总数：{result['目录总数']}")
print(f"总大小：{result['总大小(字节)']} 字节")
if result["最大文件"]:
    print(f"最大文件：{result['最大文件']['路径']}（{result['最大文件']['大小(字节)']} 字节）")
print("各类型文件数：")
for ext, count in result["各类型文件数"].items():
    print(f"  {ext:15s} : {count} 个")

# 输出为 JSON
print("\n扫描结果（JSON 格式）：")
print(json.dumps(result, ensure_ascii=False, indent=2))

print()
print(SEP)
print("Week 7 Demo 运行完毕！")
print(SEP)
