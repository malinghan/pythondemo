# Week4 — Strings & FileIO & Exceptions

## 学习目标

- [ ] 熟练使用字符串常用方法和 f-string
- [ ] 使用 open()/with 读写文件
- [ ] 使用 try/except/finally 处理异常

---

## 核心概念

### 1. 字符串常用方法

```python
s = "  Hello, Python World!  "

# 大小写
s.upper()        # "  HELLO, PYTHON WORLD!  "
s.lower()        # "  hello, python world!  "
s.title()        # "  Hello, Python World!  "

# 去空白
s.strip()        # "Hello, Python World!"
s.lstrip()       # "Hello, Python World!  "
s.rstrip()       # "  Hello, Python World!"

# 查找与替换
s.find("Python")    # 返回索引，找不到返回 -1
s.count("l")        # 统计出现次数
s.replace("Python", "World")

# 分割与拼接
"a,b,c".split(",")       # ["a", "b", "c"]
",".join(["a", "b", "c"]) # "a,b,c"

# 判断
"hello".startswith("he")  # True
"hello".endswith("lo")    # True
"123".isdigit()           # True
"abc".isalpha()           # True
```

官方文档：https://docs.python.org/zh-cn/3/library/stdtypes.html#string-methods

---

### 2. f-string 格式化

```python
name = "Alice"
score = 95.678
pi = 3.14159

# 基本用法
f"你好，{name}！"              # "你好，Alice！"

# 数字格式化
f"{score:.2f}"                 # "95.68"（保留2位小数）
f"{1000000:,}"                 # "1,000,000"（千位分隔符）
f"{0.75:.1%}"                  # "75.0%"（百分比）
f"{42:05d}"                    # "00042"（补零）

# 对齐
f"{'左对齐':<10}|"             # "左对齐      |"
f"{'右对齐':>10}|"             # "      右对齐|"
f"{'居中':^10}|"               # "    居中    |"

# 表达式
f"{2 ** 10}"                   # "1024"
f"{'大写' if score > 90 else '小写'}"
```

官方文档：https://docs.python.org/zh-cn/3/reference/lexical_analysis.html#f-strings

---

### 3. 文件读写

```
文件读写流程：

  ┌─────────┐    open()    ┌─────────┐
  │  程序    │ ──────────→ │  文件   │
  │         │             │  对象   │
  │         │ ←────────── │         │
  └─────────┘  read/write  └─────────┘
       │                        │
       └──────── close() ────────┘
                （with 自动关闭）
```

```python
# 写文件
with open("data.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.writelines(["第二行\n", "第三行\n"])

# 读文件（全部）
with open("data.txt", "r", encoding="utf-8") as f:
    content = f.read()

# 逐行读取
with open("data.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())

# 追加写入
with open("data.txt", "a", encoding="utf-8") as f:
    f.write("追加一行\n")
```

| 模式 | 含义 |
|------|------|
| `"r"` | 只读（默认） |
| `"w"` | 写入（覆盖） |
| `"a"` | 追加 |
| `"r+"` | 读写 |

官方文档：https://docs.python.org/zh-cn/3/tutorial/inputoutput.html#reading-and-writing-files

---

### 4. 异常处理

> **类比：异常处理 = 开车系安全带**
>
> 平时开车不会出事，但系上安全带（try/except）是为了万一出事时保护自己。
> 不系安全带（不处理异常）= 程序崩溃；系了安全带 = 优雅地处理错误。

```
异常处理流程：

  ┌─────────────────────┐
  │      try 块          │
  │   执行可能出错的代码  │
  └──────────┬──────────┘
             │
      ┌──────▼──────┐
      │  发生异常?   │──否──→ 继续执行
      └──────┬──────┘
             │是
      ┌──────▼──────┐
      │  except 块  │──→ 处理异常
      └──────┬──────┘
             │
      ┌──────▼──────┐
      │  finally 块 │──→ 无论如何都执行（清理资源）
      └─────────────┘
```

```python
try:
    x = int(input("请输入数字: "))
    result = 100 / x
    print(f"结果: {result}")
except ValueError:
    print("输入的不是数字！")
except ZeroDivisionError:
    print("不能除以零！")
except Exception as e:
    print(f"未知错误: {e}")
else:
    print("执行成功！")   # 没有异常时执行
finally:
    print("清理完毕。")   # 无论如何都执行
```

#### 常见异常类型

```
Exception（所有异常的基类）
├── ValueError       值错误（如 int("abc")）
├── TypeError        类型错误（如 1 + "a"）
├── ZeroDivisionError 除零错误
├── IndexError       索引越界
├── KeyError         字典键不存在
├── FileNotFoundError 文件不存在
└── AttributeError   属性不存在
```

官方文档：https://docs.python.org/zh-cn/3/tutorial/errors.html

---

## Demo 演示

运行方式：`python demo.py`

详见 [demo.py](./demo.py)（含日记本小程序）

---

## 本周小结

| 概念 | 关键点 |
|------|--------|
| str 方法 | strip/split/join/replace/find 最常用 |
| f-string | `f"{变量:.2f}"` 格式化输出 |
| with open() | 自动关闭文件，推荐写法 |
| encoding | 中文文件用 `encoding="utf-8"` |
| try/except | 捕获具体异常类型，避免裸 except |
| finally | 清理资源（关闭连接等）的好地方 |

---

## 完成标记

- [ ] 我已掌握：字符串的 10+ 个常用方法
- [ ] 我已掌握：f-string 格式化数字和对齐
- [ ] 我已掌握：with open() 读写文件
- [ ] 我已掌握：try/except/finally 异常处理
- [ ] 我已运行：demo.py 并看到日记本程序运行
