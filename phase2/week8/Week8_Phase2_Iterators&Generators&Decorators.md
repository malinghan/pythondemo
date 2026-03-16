# Week8 — Iterators & Generators & Decorators

## 学习目标

- [ ] 理解可迭代对象与迭代器的区别，掌握 `__iter__` / `__next__` 协议
- [ ] 能手动使用 `iter()` / `next()` 进行迭代
- [ ] 掌握生成器函数的写法，理解 `yield` 的惰性求值特性
- [ ] 理解生成器表达式与列表推导式的内存差异
- [ ] 掌握装饰器的原理与写法
- [ ] 能编写带参数的装饰器
- [ ] 理解 `functools.wraps` 的作用
- [ ] 熟练使用 `map`、`filter`、`zip`、`enumerate`

---

## 核心概念

### 1. 可迭代对象 vs 迭代器

```
可迭代对象 (Iterable)          迭代器 (Iterator)
┌─────────────────┐            ┌─────────────────┐
│  实现 __iter__() │  iter() →  │  实现 __iter__() │
│  list, str,     │            │  实现 __next__() │
│  dict, set ...  │            │  只能向前，不回头  │
└─────────────────┘            └─────────────────┘
                                      │ next()
                                      ▼
                               返回下一个值，耗尽时
                               抛出 StopIteration
```

**关键区别：**

| | 可迭代对象 | 迭代器 |
|--|-----------|--------|
| `__iter__` | ✅ | ✅ |
| `__next__` | ❌ | ✅ |
| 可重复迭代 | ✅ | ❌（一次性） |
| 典型例子 | list, str, dict | file, generator |

```python
# 所有迭代器也是可迭代对象
nums = [1, 2, 3]          # 可迭代对象
it = iter(nums)            # 迭代器
print(next(it))            # 1
print(next(it))            # 2
print(next(it))            # 3
# next(it)                 # StopIteration
```

> 官方文档：https://docs.python.org/zh-cn/3/glossary.html#term-iterator

---

### 2. `iter()` / `next()` 手动迭代

```python
data = ["a", "b", "c"]
it = iter(data)

while True:
    try:
        item = next(it)
        print(item)
    except StopIteration:
        break

# next() 的第二个参数是默认值，耗尽时返回而不抛异常
val = next(it, "已耗尽")
print(val)   # 已耗尽
```

> 官方文档：https://docs.python.org/zh-cn/3/library/functions.html#iter

---

### 3. 生成器函数 (Generator Function)

**类比：生成器 = 按需生产的工厂，不提前备货。**
普通函数一次性返回所有结果；生成器每次只生产一个，调用方要一个才给一个。

```python
def count_up(start, stop):
    current = start
    while current <= stop:
        yield current      # 暂停并返回值，下次从这里继续
        current += 1

gen = count_up(1, 5)
print(type(gen))           # <class 'generator'>
print(next(gen))           # 1
print(next(gen))           # 2
for n in gen:              # 继续消费剩余值
    print(n)               # 3 4 5
```

**`yield` 执行流程：**

```
调用 next(gen)
      │
      ▼
执行到 yield 语句 → 返回值给调用方，函数暂停
      │
      ▼ (下次 next)
从 yield 之后继续执行
      │
      ▼
函数结束 → 抛出 StopIteration
```

> 官方文档：https://docs.python.org/zh-cn/3/reference/expressions.html#yield-expressions

---

### 4. 生成器表达式 vs 列表推导式

```python
# 列表推导式 — 立即计算，全部存入内存
squares_list = [x**2 for x in range(1000000)]

# 生成器表达式 — 惰性求值，按需计算
squares_gen = (x**2 for x in range(1000000))
```

**内存对比：**

```
列表推导式 [x**2 for x in range(N)]
┌────┬────┬────┬────┬─ ... ─┬────┐
│  0 │  1 │  4 │  9 │  ...  │N^2 │  ← 全部 N 个元素同时在内存中
└────┴────┴────┴────┴─ ... ─┴────┘
内存占用 ∝ N

生成器表达式 (x**2 for x in range(N))
┌──────────────┐
│  状态机(小)   │  ← 只保存当前位置，内存几乎不变
└──────────────┘
内存占用 ≈ 常数
```

**选择原则：**
- 需要多次遍历、随机访问 → 列表推导式
- 数据量大、只遍历一次 → 生成器表达式

> 官方文档：https://docs.python.org/zh-cn/3/reference/expressions.html#generator-expressions

---

### 5. 装饰器 (Decorator)

**类比：装饰器 = 给函数穿衣服，不改变本体，但增加了新功能。**

```
原函数 greet()
      │
      ▼
装饰器 wrapper()
  ┌───────────────────────┐
  │  执行前的额外逻辑      │
  │  ↓                    │
  │  调用原函数 greet()    │
  │  ↓                    │
  │  执行后的额外逻辑      │
  └───────────────────────┘
      │
      ▼
返回 wrapper（替换原函数名）
```

```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("函数执行前")
        result = func(*args, **kwargs)
        print("函数执行后")
        return result
    return wrapper

@my_decorator          # 等价于: greet = my_decorator(greet)
def greet(name):
    print(f"你好，{name}！")

greet("Alice")
# 输出：
# 函数执行前
# 你好，Alice！
# 函数执行后
```

> 官方文档：https://docs.python.org/zh-cn/3/glossary.html#term-decorator

---

### 6. 带参数的装饰器

需要三层嵌套：最外层接收装饰器参数，中间层接收函数，内层是实际包装。

```python
def repeat(times):              # 第一层：接收装饰器参数
    def decorator(func):        # 第二层：接收被装饰的函数
        def wrapper(*args, **kwargs):   # 第三层：实际包装
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def say_hello():
    print("Hello!")

say_hello()   # 打印 3 次 Hello!
```

> 官方文档：https://docs.python.org/zh-cn/3/reference/compound_stmts.html#function-definitions

---

### 7. `functools.wraps` 的作用

装饰器会用 `wrapper` 替换原函数，导致原函数的元信息（`__name__`、`__doc__`）丢失。
`@functools.wraps(func)` 将原函数的元信息复制到 `wrapper` 上。

```python
import functools

def my_decorator(func):
    @functools.wraps(func)      # 保留原函数元信息
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@my_decorator
def greet():
    """打招呼函数"""
    pass

print(greet.__name__)   # greet（不加 wraps 则是 wrapper）
print(greet.__doc__)    # 打招呼函数
```

> 官方文档：https://docs.python.org/zh-cn/3/library/functools.html#functools.wraps

---

### 8. 内置高阶函数

#### `map(func, iterable)` — 映射

```python
nums = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x**2, nums))
print(squares)   # [1, 4, 9, 16, 25]
```

#### `filter(func, iterable)` — 过滤

```python
evens = list(filter(lambda x: x % 2 == 0, nums))
print(evens)     # [2, 4]
```

#### `zip(*iterables)` — 并行迭代

```python
names = ["Alice", "Bob", "Carol"]
scores = [90, 85, 92]
for name, score in zip(names, scores):
    print(f"{name}: {score}")
```

#### `enumerate(iterable, start=0)` — 带索引迭代

```python
fruits = ["苹果", "香蕉", "橙子"]
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")
# 1. 苹果
# 2. 香蕉
# 3. 橙子
```

> 官方文档：https://docs.python.org/zh-cn/3/library/functions.html

---

## Demo演示

运行本周演示代码：

```bash
python phase2/week8/demo.py
```

demo.py 涵盖：自定义迭代器、生成器函数（斐波那契）、生成器表达式内存对比、计时装饰器、重试装饰器、`functools.wraps`、`map/filter/zip/enumerate`，以及综合小项目"数据处理流水线"。

---

## 本周小结

| 概念 | 核心关键字/函数 | 典型用途 |
|------|----------------|---------|
| 迭代器协议 | `__iter__`, `__next__` | 自定义可迭代类 |
| 手动迭代 | `iter()`, `next()` | 精细控制迭代过程 |
| 生成器函数 | `yield` | 惰性序列、节省内存 |
| 生成器表达式 | `(expr for x in ...)` | 大数据集的惰性处理 |
| 装饰器 | `@decorator` | 日志、计时、权限、重试 |
| 带参数装饰器 | 三层嵌套 | 可配置的装饰器 |
| `functools.wraps` | `@wraps(func)` | 保留函数元信息 |
| 高阶函数 | `map`, `filter`, `zip`, `enumerate` | 函数式风格数据处理 |

---

## 完成标记

- [ ] 阅读完所有核心概念
- [ ] 运行并理解 demo.py 中的每个示例
- [ ] 能手写一个自定义迭代器类
- [ ] 能用 `yield` 写一个生成器函数
- [ ] 能解释生成器表达式与列表推导式的内存差异
- [ ] 能写一个计时装饰器并正确使用 `functools.wraps`
- [ ] 能写一个带参数的装饰器
- [ ] 能用 `map`/`filter`/`zip` 替代等价的 for 循环
