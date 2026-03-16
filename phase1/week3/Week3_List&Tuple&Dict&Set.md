# Week3 — List & Tuple & Dict & Set

## 学习目标

- [ ] 掌握四种内置数据结构的特性和使用场景
- [ ] 熟练使用各数据结构的常用方法
- [ ] 理解并使用列表/字典推导式

---

## 核心概念

### 1. 四种数据结构对比

```
┌──────────┬──────────┬──────────┬──────────┬──────────┐
│  特性     │  list    │  tuple   │  dict    │  set     │
├──────────┼──────────┼──────────┼──────────┼──────────┤
│ 符号      │  [ ]     │  ( )     │  { }     │  { }     │
│ 有序      │  ✓       │  ✓       │  ✓(3.7+) │  ✗       │
│ 可修改    │  ✓       │  ✗       │  ✓       │  ✓       │
│ 允许重复  │  ✓       │  ✓       │ key唯一  │  ✗       │
│ 索引访问  │  ✓       │  ✓       │ key访问  │  ✗       │
└──────────┴──────────┴──────────┴──────────┴──────────┘
```

> **类比：**
> - `list`  = 购物清单（有序、可增删改）
> - `tuple` = 身份证号码（固定不变，不可修改）
> - `dict`  = 通讯录（姓名→电话，键值对）
> - `set`   = 签到表（只记录"来过没有"，自动去重）

---

### 2. list（列表）

```python
# 创建
fruits = ["苹果", "香蕉", "橙子"]
mixed = [1, "hello", True, 3.14]   # 可混合类型

# 索引（从0开始，负数从末尾）
fruits[0]    # "苹果"
fruits[-1]   # "橙子"

# 切片 [start:stop:step]
fruits[0:2]  # ["苹果", "香蕉"]
fruits[::-1] # 反转

# 常用方法
fruits.append("葡萄")       # 末尾添加
fruits.insert(1, "芒果")    # 指定位置插入
fruits.remove("香蕉")       # 删除指定值
fruits.pop()                # 删除并返回末尾元素
fruits.sort()               # 原地排序
len(fruits)                 # 长度
```

内存示意：
```
索引:   0       1       2
      ┌───────┬───────┬───────┐
list  │ "苹果" │ "香蕉" │ "橙子" │
      └───────┴───────┴───────┘
负索引: -3      -2      -1
```

官方文档：https://docs.python.org/zh-cn/3/tutorial/datastructures.html#more-on-lists

---

### 3. tuple（元组）

```python
# 创建
point = (3, 4)
rgb = (255, 128, 0)
single = (42,)    # 单元素元组，注意逗号！

# 访问（同 list，但不能修改）
point[0]   # 3

# 解包
x, y = point
print(x, y)   # 3 4

# 用途：函数多返回值、固定数据
def get_size():
    return 1920, 1080   # 实际返回 tuple

width, height = get_size()
```

官方文档：https://docs.python.org/zh-cn/3/tutorial/datastructures.html#tuples-and-sequences

---

### 4. dict（字典）

```python
# 创建
contacts = {
    "Alice": "138-0000-1111",
    "Bob":   "139-0000-2222",
}

# 访问
contacts["Alice"]              # "138-0000-1111"
contacts.get("Charlie", "无")  # 安全访问，键不存在返回默认值

# 增改删
contacts["Dave"] = "137-0000-3333"   # 新增
contacts["Alice"] = "138-9999-0000"  # 修改
del contacts["Bob"]                   # 删除

# 遍历
for name, phone in contacts.items():
    print(f"{name}: {phone}")

# 常用方法
contacts.keys()    # 所有键
contacts.values()  # 所有值
contacts.items()   # 所有键值对
"Alice" in contacts  # 判断键是否存在
```

官方文档：https://docs.python.org/zh-cn/3/tutorial/datastructures.html#dictionaries

---

### 5. set（集合）

```python
# 创建
signed_in = {"Alice", "Bob", "Alice"}  # 自动去重
print(signed_in)   # {"Alice", "Bob"}

# 常用操作
signed_in.add("Charlie")
signed_in.discard("Bob")   # 删除（不存在也不报错）

# 集合运算
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a | b   # 并集 {1,2,3,4,5,6}
a & b   # 交集 {3,4}
a - b   # 差集 {1,2}
a ^ b   # 对称差 {1,2,5,6}
```

官方文档：https://docs.python.org/zh-cn/3/tutorial/datastructures.html#sets

---

### 6. 推导式

```python
# 列表推导式
squares = [x**2 for x in range(1, 6)]
# [1, 4, 9, 16, 25]

evens = [x for x in range(20) if x % 2 == 0]
# [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# 字典推导式
word_len = {w: len(w) for w in ["apple", "banana", "cherry"]}
# {"apple": 5, "banana": 6, "cherry": 6}

# 集合推导式
unique_lens = {len(w) for w in ["hi", "hello", "hey"]}
# {2, 5, 3}
```

官方文档：https://docs.python.org/zh-cn/3/tutorial/datastructures.html#list-comprehensions

---

## Demo 演示

运行方式：`python demo.py`

详见 [demo.py](./demo.py)（含学生信息管理小程序）

---

## 本周小结

| 结构 | 创建 | 可变 | 有序 | 去重 | 典型用途 |
|------|------|------|------|------|----------|
| list | `[]` | ✓ | ✓ | ✗ | 有序集合、队列 |
| tuple | `()` | ✗ | ✓ | ✗ | 固定数据、多返回值 |
| dict | `{}` | ✓ | ✓ | key唯一 | 键值映射、配置 |
| set | `{}` | ✓ | ✗ | ✓ | 去重、集合运算 |

---

## 完成标记

- [ ] 我已掌握：list 的增删改查和切片
- [ ] 我已掌握：tuple 的不可变性和解包
- [ ] 我已掌握：dict 的键值操作和遍历
- [ ] 我已掌握：set 的去重和集合运算
- [ ] 我已掌握：列表/字典推导式
- [ ] 我已运行：demo.py 并理解学生管理程序
