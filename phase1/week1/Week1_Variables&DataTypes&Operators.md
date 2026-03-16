# Week1 — Variables & DataTypes & Operators

## 学习目标

- [ ] 安装 Python 并运行第一个程序
- [ ] 理解变量的概念和赋值方式
- [ ] 掌握 Python 基本数据类型
- [ ] 熟悉常用运算符

---

## 核心概念

### 1. Python 数据类型分类

```
Python 数据类型
├── 数值型 (Numeric)
│   ├── int      整数       42, -7, 0
│   ├── float    浮点数     3.14, -0.5
│   └── complex  复数       2+3j
├── 文本型 (Text)
│   └── str      字符串     "hello", 'world'
├── 布尔型 (Boolean)
│   └── bool     真/假      True, False
└── 空值 (None)
    └── NoneType 空         None
```

> **类比：变量 = 贴了标签的盒子**
>
> 想象你有很多盒子，每个盒子上贴一个标签（变量名），盒子里装着东西（值）。
> `age = 18` 就是：找一个盒子，贴上 "age" 标签，放入数字 18。
> 随时可以换盒子里的东西，也可以把一个盒子的内容复制给另一个盒子。

---

### 2. 变量赋值

```python
# 单变量赋值
name = "Alice"
age = 25
height = 1.68
is_student = True
nothing = None

# 多变量同时赋值
x = y = z = 0

# 解包赋值
a, b, c = 1, 2, 3
```

官方文档：https://docs.python.org/zh-cn/3/reference/simple_stmts.html#assignment-statements

---

### 3. 基本数据类型详解

#### int（整数）
```python
x = 42
y = -7
big = 1_000_000   # 下划线分隔，提高可读性
```

#### float（浮点数）
```python
pi = 3.14159
e = 2.718
sci = 1.5e3       # 科学计数法，等于 1500.0
```

#### str（字符串）
```python
s1 = "双引号字符串"
s2 = '单引号字符串'
s3 = """
多行
字符串
"""
```

#### bool（布尔值）
```python
t = True
f = False
# 注意：Python 中 True/False 首字母大写
```

#### None（空值）
```python
result = None   # 表示"没有值"或"未知"
```

官方文档：https://docs.python.org/zh-cn/3/library/stdtypes.html

---

### 4. 运算符

#### 算术运算符
```
+   加法        5 + 3 = 8
-   减法        5 - 3 = 2
*   乘法        5 * 3 = 15
/   除法        5 / 2 = 2.5   (结果始终是 float)
//  整除        5 // 2 = 2
%   取余        5 % 2 = 1
**  幂运算      2 ** 3 = 8
```

#### 比较运算符（结果为 bool）
```
==  等于        3 == 3  → True
!=  不等于      3 != 4  → True
>   大于        5 > 3   → True
<   小于        3 < 5   → True
>=  大于等于    5 >= 5  → True
<=  小于等于    3 <= 4  → True
```

#### 逻辑运算符
```
and  与    True and False → False
or   或    True or False  → True
not  非    not True       → False
```

#### 类型转换
```python
int("42")      # → 42
float("3.14")  # → 3.14
str(100)       # → "100"
bool(0)        # → False
bool(1)        # → True
```

官方文档：https://docs.python.org/zh-cn/3/reference/expressions.html#operator-precedence

---

## Demo 演示

运行方式：`python demo.py`

详见 [demo.py](./demo.py)

---

## 本周小结

| 概念 | 关键点 |
|------|--------|
| 变量 | 用 `=` 赋值，名称区分大小写 |
| int/float | 整数 vs 浮点数，`/` 结果是 float |
| str | 用引号包裹，支持多行 |
| bool | `True` / `False`，首字母大写 |
| None | 表示空值，不是 0 也不是空字符串 |
| 运算符 | `//` 整除，`**` 幂，`%` 取余 |

---

## 完成标记

- [ ] 我已掌握：变量赋值和命名规则
- [ ] 我已掌握：5 种基本数据类型及其区别
- [ ] 我已掌握：算术、比较、逻辑运算符
- [ ] 我已掌握：类型转换函数 int/float/str/bool
- [ ] 我已运行：demo.py 并理解每一行代码
