# Week7 — Modules & Packages & StandardLibrary

## 学习目标

- [ ] 理解模块的概念，掌握 import、from...import、as 的用法
- [ ] 理解包的结构，知道 `__init__.py` 的作用
- [ ] 掌握 `__name__ == "__main__"` 的使用场景
- [ ] 熟悉标准库常用模块：os、sys、datetime、json、re、collections、pathlib
- [ ] 了解第三方包管理：pip、requirements.txt、venv

---

## 核心概念

### 1. 模块 (Module)

每一个 `.py` 文件就是一个模块。模块让代码可以被复用和组织。

**导入方式：**

```python
import os                        # 导入整个模块
from os import path              # 只导入模块中的某个名称
from os import path as p         # 导入并起别名
import datetime as dt            # 给模块起别名
from os import *                 # 导入所有公开名称（不推荐）
```

**搜索顺序：** Python 按照 `sys.path` 列表中的路径依次查找模块。

> 官方文档：https://docs.python.org/zh-cn/3/tutorial/modules.html

---

### 2. 包 (Package)

包是一个包含 `__init__.py` 文件的目录，用于组织多个模块。

```
mypackage/                  ← 包目录
├── __init__.py             ← 标志这是一个包（可以为空）
├── module_a.py             ← 子模块 A
├── module_b.py             ← 子模块 B
└── subpackage/             ← 子包
    ├── __init__.py
    └── module_c.py
```

**导入包中的模块：**

```python
import mypackage.module_a
from mypackage import module_b
from mypackage.subpackage import module_c
```

> 官方文档：https://docs.python.org/zh-cn/3/tutorial/modules.html#packages

---

### 3. `__name__ == "__main__"` 的作用

**类比：像一个开关** — 直接运行脚本时开关打开，被其他模块导入时开关关闭。

```python
def greet():
    print("Hello!")

if __name__ == "__main__":
    # 只有直接运行此文件时才执行
    greet()
```

| 运行方式 | `__name__` 的值 | if 块是否执行 |
|----------|----------------|--------------|
| `python myfile.py` | `"__main__"` | 执行 |
| `import myfile` | `"myfile"` | 不执行 |

> 官方文档：https://docs.python.org/zh-cn/3/library/__main__.html

---

### 4. 标准库常用模块

#### 4.1 `os` — 操作系统接口

```python
import os

os.getcwd()                        # 获取当前工作目录
os.listdir(".")                    # 列出目录内容
os.path.join("dir", "file.txt")   # 拼接路径（跨平台）
os.path.exists("/some/path")       # 判断路径是否存在
os.path.isfile("file.txt")         # 是否是文件
os.path.isdir("mydir")             # 是否是目录
os.makedirs("a/b/c", exist_ok=True) # 递归创建目录
os.rename("old.txt", "new.txt")    # 重命名
os.remove("file.txt")              # 删除文件
```

> 官方文档：https://docs.python.org/zh-cn/3/library/os.html

---

#### 4.2 `sys` — 系统相关参数

```python
import sys

sys.argv          # 命令行参数列表，argv[0] 是脚本名
sys.path          # 模块搜索路径列表
sys.version       # Python 版本字符串
sys.exit(0)       # 退出程序，0 表示正常退出
sys.platform      # 操作系统平台标识
```

**示例：读取命令行参数**

```python
# 运行: python script.py hello world
import sys
print(sys.argv)   # ['script.py', 'hello', 'world']
```

> 官方文档：https://docs.python.org/zh-cn/3/library/sys.html

---

#### 4.3 `datetime` — 日期与时间

```python
from datetime import datetime, date, timedelta

now = datetime.now()                        # 当前日期时间
today = date.today()                        # 今天日期
dt = datetime(2024, 1, 15, 10, 30, 0)      # 指定日期时间

# 格式化输出
print(now.strftime("%Y-%m-%d %H:%M:%S"))   # 2024-01-15 10:30:00

# 解析字符串
dt = datetime.strptime("2024-01-15", "%Y-%m-%d")

# 时间运算
tomorrow = today + timedelta(days=1)
delta = datetime(2024, 12, 31) - datetime.now()
print(f"距年底还有 {delta.days} 天")
```

> 官方文档：https://docs.python.org/zh-cn/3/library/datetime.html

---

#### 4.4 `json` — JSON 数据处理

```python
import json

data = {"name": "Alice", "age": 30, "scores": [95, 87, 92]}

# Python 对象 → JSON 字符串
json_str = json.dumps(data, ensure_ascii=False, indent=2)

# JSON 字符串 → Python 对象
obj = json.loads(json_str)

# 写入文件
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# 从文件读取
with open("data.json", "r", encoding="utf-8") as f:
    obj = json.load(f)
```

| 函数 | 方向 | 目标 |
|------|------|------|
| `dumps` | Python → 字符串 | 内存 |
| `loads` | 字符串 → Python | 内存 |
| `dump` | Python → 文件 | 文件 |
| `load` | 文件 → Python | 文件 |

> 官方文档：https://docs.python.org/zh-cn/3/library/json.html

---

#### 4.5 `re` — 正则表达式

```python
import re

text = "联系邮箱：alice@example.com 或 bob@test.org"

# match — 从字符串开头匹配
m = re.match(r"\d+", "123abc")

# search — 搜索整个字符串，返回第一个匹配
m = re.search(r"\w+@\w+\.\w+", text)
print(m.group())   # alice@example.com

# findall — 返回所有匹配的列表
emails = re.findall(r"\w+@\w+\.\w+", text)
print(emails)      # ['alice@example.com', 'bob@test.org']

# sub — 替换匹配内容
result = re.sub(r"\w+@\w+\.\w+", "***", text)

# 常用元字符
# \d 数字  \w 字母数字下划线  \s 空白  . 任意字符
# * 0或多次  + 1或多次  ? 0或1次  {n,m} n到m次
# ^ 开头  $ 结尾  [] 字符集  () 分组
```

> 官方文档：https://docs.python.org/zh-cn/3/library/re.html

---

#### 4.6 `collections` — 容器数据类型

```python
from collections import Counter, defaultdict, namedtuple

# Counter — 计数器
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
c = Counter(words)
print(c)                    # Counter({'apple': 3, 'banana': 2, 'cherry': 1})
print(c.most_common(2))     # [('apple', 3), ('banana', 2)]

# defaultdict — 带默认值的字典
dd = defaultdict(list)
dd["fruits"].append("apple")   # 键不存在时自动创建空列表
dd["fruits"].append("banana")

# namedtuple — 具名元组
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p.x, p.y)   # 3 4
print(p)          # Point(x=3, y=4)
```

> 官方文档：https://docs.python.org/zh-cn/3/library/collections.html

---

#### 4.7 `pathlib` — 现代路径处理

```python
from pathlib import Path

p = Path(".")                      # 当前目录
p = Path("/Users/alice/project")   # 绝对路径

# 路径拼接（用 / 运算符）
config = p / "config" / "settings.json"

# 常用属性和方法
p.name          # 文件名（含扩展名）
p.stem          # 文件名（不含扩展名）
p.suffix        # 扩展名，如 '.py'
p.parent        # 父目录
p.exists()      # 是否存在
p.is_file()     # 是否是文件
p.is_dir()      # 是否是目录

# 遍历目录
for f in Path(".").iterdir():
    print(f)

# 递归查找所有 .py 文件
for f in Path(".").rglob("*.py"):
    print(f)

# 读写文件
text = Path("readme.txt").read_text(encoding="utf-8")
Path("output.txt").write_text("内容", encoding="utf-8")
```

> 官方文档：https://docs.python.org/zh-cn/3/library/pathlib.html

---

### 5. 第三方包管理

#### pip — 包安装工具

```bash
pip install requests              # 安装包
pip install requests==2.28.0      # 安装指定版本
pip uninstall requests            # 卸载包
pip list                          # 列出已安装的包
pip show requests                 # 查看包信息
pip install --upgrade requests    # 升级包
```

#### requirements.txt — 依赖清单

```bash
# 导出当前环境依赖
pip freeze > requirements.txt

# 根据清单安装所有依赖
pip install -r requirements.txt
```

`requirements.txt` 示例：
```
requests==2.28.2
numpy>=1.23.0
pandas
```

#### venv — 虚拟环境

```bash
python -m venv venv              # 创建虚拟环境
source venv/bin/activate         # 激活（macOS/Linux）
venv\Scripts\activate            # 激活（Windows）
deactivate                       # 退出虚拟环境
```

> 官方文档：https://docs.python.org/zh-cn/3/library/venv.html

---

## Demo演示

运行本周演示代码：

```bash
python phase2/week7/demo.py
```

demo.py 涵盖：os、datetime、json、re、collections、pathlib 的实际用法，以及一个综合小项目"项目信息扫描器"。

---

## 本周小结

| 模块 | 核心用途 | 关键函数/类 |
|------|----------|------------|
| `os` | 文件系统操作 | `getcwd`, `listdir`, `path.join`, `makedirs` |
| `sys` | 系统参数 | `argv`, `path`, `exit` |
| `datetime` | 日期时间处理 | `datetime.now()`, `strftime`, `timedelta` |
| `json` | JSON 序列化 | `dumps/loads`, `dump/load` |
| `re` | 正则表达式 | `match`, `search`, `findall`, `sub` |
| `collections` | 高级容器 | `Counter`, `defaultdict`, `namedtuple` |
| `pathlib` | 现代路径操作 | `Path`, `/` 运算符, `rglob` |
| `pip/venv` | 包管理 | `install`, `freeze`, `venv` |

---

## 完成标记

- [ ] 阅读完所有核心概念
- [ ] 运行并理解 demo.py 中的每个示例
- [ ] 能独立使用 os、datetime、json 完成文件读写任务
- [ ] 能用 re 写简单的文本匹配规则
- [ ] 能用 Counter 统计词频
- [ ] 能用 pathlib 替代 os.path 进行路径操作
- [ ] 创建过虚拟环境并安装过第三方包
