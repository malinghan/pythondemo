# Phase 1 — Basic 基础入门总结

## 阶段概览

| 周次 | 主题 | 文档 |
|------|------|------|
| Week 1 | Variables & DataTypes & Operators | [week1/Week1_Variables&DataTypes&Operators.md](./week1/Week1_Variables&DataTypes&Operators.md) |
| Week 2 | Conditionals & Loops & Functions | [week2/Week2_Conditionals&Loops&Functions.md](./week2/Week2_Conditionals&Loops&Functions.md) |
| Week 3 | List & Tuple & Dict & Set | [week3/Week3_List&Tuple&Dict&Set.md](./week3/Week3_List&Tuple&Dict&Set.md) |
| Week 4 | Strings & FileIO & Exceptions | [week4/Week4_Strings&FileIO&Exceptions.md](./week4/Week4_Strings&FileIO&Exceptions.md) |

---

## 知识点汇总

### Week 1 — Variables & DataTypes & Operators

**变量**
- 用 `=` 赋值，动态类型，无需声明
- 支持多变量赋值 `x = y = 0` 和解包赋值 `a, b = 1, 2`
- 变量名区分大小写，不能以数字开头

**基本数据类型**

| 类型 | 示例 | 说明 |
|------|------|------|
| `int` | `42`, `-7` | 整数，无大小限制 |
| `float` | `3.14`, `1.5e3` | 浮点数，`/` 结果始终是 float |
| `str` | `"hello"` | 字符串，不可变 |
| `bool` | `True`, `False` | 首字母大写 |
| `None` | `None` | 空值，不是 0 也不是空字符串 |

**运算符**

| 类别 | 运算符 | 注意点 |
|------|--------|--------|
| 算术 | `+ - * / // % **` | `//` 整除，`**` 幂，`/` 结果是 float |
| 比较 | `== != > < >= <=` | 结果为 `bool` |
| 逻辑 | `and or not` | 短路求值 |
| 类型转换 | `int() float() str() bool()` | 转换失败抛 `ValueError` |

---

### Week 2 — Conditionals & Loops & Functions

**条件语句**
- `if / elif / else`，用缩进（4个空格）表示代码块
- Python 没有 `switch`，多分支用 `elif` 链

**循环**

| 语句 | 用途 | 注意点 |
|------|------|--------|
| `for x in iterable` | 遍历序列 | `range(start, stop, step)` 生成数字 |
| `while 条件` | 条件为真时循环 | 必须更新条件，否则死循环 |
| `break` | 立即退出循环 | 只退出最近一层 |
| `continue` | 跳过本次，进入下一次 | 只影响最近一层 |

**函数**
- `def 函数名(参数):` 定义，`return` 返回值（无 return 则返回 `None`）
- 支持默认参数：`def f(x, y=10)`，默认参数必须放在最后
- 支持多返回值：`return a, b`（本质是 tuple）
- 函数内变量是局部变量，外部不可访问

---

### Week 3 — List & Tuple & Dict & Set

**四种数据结构对比**

| 结构 | 符号 | 有序 | 可变 | 去重 | 典型用途 |
|------|------|------|------|------|----------|
| `list` | `[]` | ✓ | ✓ | ✗ | 有序集合、队列 |
| `tuple` | `()` | ✓ | ✗ | ✗ | 固定数据、多返回值 |
| `dict` | `{}` | ✓(3.7+) | ✓ | key 唯一 | 键值映射、配置 |
| `set` | `{}` | ✗ | ✓ | ✓ | 去重、集合运算 |

**list 核心操作**
```python
lst.append(x)       # 末尾添加
lst.insert(i, x)    # 指定位置插入
lst.remove(x)       # 删除第一个匹配值
lst.pop()           # 删除并返回末尾元素
lst[start:stop:step] # 切片
sorted(lst)         # 返回新列表，lst.sort() 原地排序
```

**dict 核心操作**
```python
d.get(key, default) # 安全取值
d.keys() / d.values() / d.items()
key in d            # 判断键是否存在
```

**set 核心操作**
```python
a | b   # 并集
a & b   # 交集
a - b   # 差集
a ^ b   # 对称差
```

**推导式**
```python
[x**2 for x in range(5)]              # 列表推导式
{k: len(k) for k in ["a", "bb"]}      # 字典推导式
{x for x in lst}                       # 集合推导式
```

---

### Week 4 — Strings & FileIO & Exceptions

**字符串常用方法**

| 方法 | 说明 |
|------|------|
| `strip() / lstrip() / rstrip()` | 去除空白 |
| `upper() / lower() / title()` | 大小写转换 |
| `split(sep)` | 分割为列表 |
| `sep.join(lst)` | 列表拼接为字符串 |
| `replace(old, new)` | 替换 |
| `find(sub)` | 查找，找不到返回 `-1` |
| `startswith() / endswith()` | 前缀/后缀判断 |
| `isdigit() / isalpha()` | 类型判断 |

**f-string 格式化**
```python
f"{value:.2f}"    # 保留2位小数
f"{value:,}"      # 千位分隔符
f"{value:.1%}"    # 百分比
f"{value:>10}"    # 右对齐，宽度10
```

**文件读写**
```python
with open("file.txt", "r", encoding="utf-8") as f:
    content = f.read()          # 全部读取
    lines = f.readlines()       # 按行读取为列表

with open("file.txt", "w", encoding="utf-8") as f:
    f.write("内容\n")           # 写入（覆盖）

with open("file.txt", "a", encoding="utf-8") as f:
    f.write("追加\n")           # 追加
```

**异常处理**
```python
try:
    # 可能出错的代码
except ValueError:
    # 处理特定异常
except Exception as e:
    # 处理所有异常
else:
    # 无异常时执行
finally:
    # 无论如何都执行（清理资源）
```

常见异常：`ValueError` / `TypeError` / `ZeroDivisionError` / `IndexError` / `KeyError` / `FileNotFoundError`

---

## 阶段完成检查

- [ ] Week 1：能写变量赋值、类型转换、运算表达式
- [ ] Week 2：能用 if/for/while/def 写逻辑控制程序
- [ ] Week 3：能灵活使用 list/tuple/dict/set 及推导式
- [ ] Week 4：能处理字符串、读写文件、捕获异常
- [ ] 全部 demo.py 已运行并理解

---

## 官方文档索引

| 主题 | 链接 |
|------|------|
| 内置类型 | https://docs.python.org/zh-cn/3/library/stdtypes.html |
| 控制流 | https://docs.python.org/zh-cn/3/tutorial/controlflow.html |
| 数据结构 | https://docs.python.org/zh-cn/3/tutorial/datastructures.html |
| 文件 I/O | https://docs.python.org/zh-cn/3/tutorial/inputoutput.html |
| 异常处理 | https://docs.python.org/zh-cn/3/tutorial/errors.html |
