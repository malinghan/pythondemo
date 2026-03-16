# Phase 2 — Advanced 进阶提升总结

## 阶段概览

| 周次 | 主题 | 文档 |
|------|------|------|
| Week 5 | Classes & Objects & Inheritance | [week5/Week5_Phase2_Classes&Objects&Inheritance.md](./week5/Week5_Phase2_Classes&Objects&Inheritance.md) |
| Week 6 | Encapsulation & Polymorphism & MagicMethods | [week6/Week6_Phase2_Encapsulation&Polymorphism&MagicMethods.md](./week6/Week6_Phase2_Encapsulation&Polymorphism&MagicMethods.md) |
| Week 7 | Modules & Packages & StandardLibrary | [week7/Week7_Phase2_Modules&Packages&StandardLibrary.md](./week7/Week7_Phase2_Modules&Packages&StandardLibrary.md) |
| Week 8 | Iterators & Generators & Decorators | [week8/Week8_Phase2_Iterators&Generators&Decorators.md](./week8/Week8_Phase2_Iterators&Generators&Decorators.md) |

---

## 知识点汇总

### Week 5 — Classes & Objects & Inheritance

**类与实例**

```
类（Class）= 设计图纸
                │
    ┌───────────┼───────────┐
    ▼           ▼           ▼
实例1         实例2         实例3
（按图纸造出的不同房子，各自独立）
```

- `class` 定义类，`__init__` 是构造方法，`self` 指向当前实例
- 实例属性：每个实例独有（在 `__init__` 中用 `self.x = ...` 定义）
- 类属性：所有实例共享（直接在类体中定义）

**三种方法对比**

| 方法类型 | 装饰器 | 第一个参数 | 典型用途 |
|----------|--------|------------|----------|
| 实例方法 | 无 | `self` | 操作实例数据 |
| 类方法 | `@classmethod` | `cls` | 工厂方法、操作类属性 |
| 静态方法 | `@staticmethod` | 无 | 工具函数，与类/实例无关 |

**继承**

```
Animal（父类）
├── Dog（子类，继承 Animal）
└── Cat（子类，继承 Animal）
```

- 子类用 `super().__init__()` 调用父类构造方法
- 方法重写（override）：子类定义同名方法覆盖父类行为
- `__str__` 控制 `print(obj)` 的输出；`__repr__` 控制调试时的显示

---

### Week 6 — Encapsulation & Polymorphism & MagicMethods

**封装**

| 命名 | 含义 | 外部访问 |
|------|------|----------|
| `name` | 公开 | 可以 |
| `_name` | 受保护（约定） | 技术上可以，不建议 |
| `__name` | 私有（名称改写） | 不能直接访问 |

- `@property` 让方法像属性一样使用，可在 setter 中加验证逻辑
- `@x.setter` 配合 `@property` 实现可写属性

**多态**

```
        同一方法名 area()
               │
    ┌──────────┼──────────┐
    ▼          ▼          ▼
 Circle     Rectangle  Triangle
 π r²        w × h     海伦公式
```

- 同一接口，不同实现；用统一方式处理不同类型对象
- 鸭子类型：不检查类型，只要有所需方法就能用

**常用魔术方法速查**

| 魔术方法 | 触发操作 |
|----------|----------|
| `__len__` | `len(obj)` |
| `__getitem__` | `obj[key]` |
| `__contains__` | `item in obj` |
| `__eq__` | `obj == other` |
| `__lt__` | `obj < other` |
| `__add__` | `obj + other` |
| `__str__` | `str(obj)` / `print(obj)` |
| `__repr__` | `repr(obj)` |
| `__abs__` | `abs(obj)` |
| `__bool__` | `bool(obj)` |

- 抽象基类 `ABC` + `@abstractmethod`：强制子类实现指定方法

---

### Week 7 — Modules & Packages & StandardLibrary

**模块与包**

```
myproject/
├── main.py
└── utils/                  ← 包（目录）
    ├── __init__.py         ← 标志这是一个包
    ├── math_utils.py       ← 模块
    └── string_utils.py     ← 模块
```

- `import module` / `from module import name` / `import module as alias`
- `if __name__ == "__main__":` — 直接运行时执行，被导入时跳过

**标准库常用模块速查**

| 模块 | 核心用途 | 常用 API |
|------|----------|----------|
| `os` | 文件系统操作 | `os.path.join/exists/isfile`, `os.listdir`, `os.getcwd` |
| `sys` | 解释器交互 | `sys.argv`, `sys.path`, `sys.exit` |
| `datetime` | 日期时间 | `datetime.now()`, `timedelta`, `strftime` |
| `json` | JSON 序列化 | `json.dumps/loads`, `json.dump/load` |
| `re` | 正则表达式 | `re.match/search/findall/sub/compile` |
| `collections` | 扩展容器 | `Counter`, `defaultdict`, `namedtuple`, `deque` |
| `pathlib` | 现代路径操作 | `Path(...)`, `.exists()`, `.glob()`, `.read_text()` |

**包管理**
```bash
pip install requests          # 安装
pip freeze > requirements.txt # 导出依赖
pip install -r requirements.txt # 从文件安装
python -m venv venv           # 创建虚拟环境
source venv/bin/activate      # 激活（macOS/Linux）
```

---

### Week 8 — Iterators & Generators & Decorators

**迭代器协议**

```
Iterable（可迭代对象）
    │  __iter__() 返回
    ▼
Iterator（迭代器）
    │  __next__() 逐个产出
    ▼
  元素1 → 元素2 → 元素3 → StopIteration
```

- 实现了 `__iter__` 的对象是可迭代对象
- 同时实现了 `__iter__` 和 `__next__` 的对象是迭代器

**生成器**

```python
# 生成器函数：用 yield 代替 return，按需产出值
def fibonacci():
    a, b = 0, 1
    while True:
        yield a          # 暂停并产出，下次从这里继续
        a, b = b, a + b
```

- 生成器 = 按需生产的工厂，不提前备货，节省内存
- 生成器表达式 `(x**2 for x in range(n))` vs 列表推导式 `[x**2 for x in range(n)]`：前者惰性，后者立即计算

**装饰器**

```
原函数 func
    │
    ▼  decorator 包装
┌─────────────────┐
│  wrapper()      │
│  ┌───────────┐  │
│  │  func()   │  │  ← 原函数在里面，行为不变
│  └───────────┘  │
└─────────────────┘
```

```python
def my_decorator(func):
    @functools.wraps(func)   # 保留原函数的 __name__ 和 __doc__
    def wrapper(*args, **kwargs):
        # 前置逻辑
        result = func(*args, **kwargs)
        # 后置逻辑
        return result
    return wrapper

@my_decorator   # 等价于 func = my_decorator(func)
def func(): ...
```

**内置高阶函数速查**

| 函数 | 用途 | 示例 |
|------|------|------|
| `map(f, iterable)` | 对每个元素应用函数 | `map(str, [1,2,3])` |
| `filter(f, iterable)` | 过滤满足条件的元素 | `filter(None, [0,1,2])` |
| `zip(a, b)` | 并行迭代多个序列 | `zip([1,2], ['a','b'])` |
| `enumerate(iterable)` | 带索引迭代 | `enumerate(['a','b'], start=1)` |

---

## 阶段完成检查

- [ ] Week 5：能用 OOP 设计类体系，理解继承与方法重写
- [ ] Week 6：能用封装保护数据，用多态统一接口，实现魔术方法
- [ ] Week 7：能组织模块与包，熟练使用 os/datetime/json/re/collections
- [ ] Week 8：能写生成器函数、装饰器，理解惰性求值
- [ ] 全部 demo.py 已运行并理解

---

## 官方文档索引

| 主题 | 链接 |
|------|------|
| 类与继承 | https://docs.python.org/zh-cn/3/tutorial/classes.html |
| 魔术方法 | https://docs.python.org/zh-cn/3/reference/datamodel.html#special-method-names |
| 抽象基类 | https://docs.python.org/zh-cn/3/library/abc.html |
| 标准库概览 | https://docs.python.org/zh-cn/3/library/index.html |
| 迭代器类型 | https://docs.python.org/zh-cn/3/library/stdtypes.html#iterator-types |
| 生成器 | https://docs.python.org/zh-cn/3/reference/expressions.html#yield-expressions |
| functools | https://docs.python.org/zh-cn/3/library/functools.html |
