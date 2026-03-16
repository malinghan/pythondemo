# Week6 — Encapsulation & Polymorphism & MagicMethods

---

## 学习目标

- [ ] 理解封装的概念，掌握 `_x` 和 `__x` 命名约定
- [ ] 掌握 `@property` 实现 getter/setter，控制属性访问
- [ ] 理解多态的概念，能用统一接口操作不同类型对象
- [ ] 理解鸭子类型，写出灵活的 Python 风格代码
- [ ] 掌握常用魔术方法：`__len__`、`__getitem__`、`__contains__`、`__eq__`、`__lt__`、`__add__`
- [ ] 了解抽象基类 ABC，能定义强制子类实现的接口

---

## 核心概念

### 1. 封装 (Encapsulation)

**封装 = 手机外壳，只暴露按钮，隐藏内部电路**

封装的目的是隐藏内部实现细节，只对外暴露必要的接口，防止外部代码随意修改内部状态。

Python 通过命名约定实现封装（非强制，靠开发者自觉）：

| 命名方式 | 含义 | 可访问性 |
|----------|------|----------|
| `name` | 公开属性 | 任何地方都可访问 |
| `_name` | 受保护属性（单下划线） | 约定"内部使用"，外部技术上可访问但不建议 |
| `__name` | 私有属性（双下划线） | 触发名称改写（name mangling），外部无法直接访问 |

```python
class BankAccount:
    def __init__(self, balance):
        self.owner = "张三"       # 公开
        self._log = []            # 受保护，内部日志
        self.__balance = balance  # 私有，余额不能随意改

    def deposit(self, amount):    # 通过方法暴露操作接口
        self.__balance += amount
```

名称改写规则：`__balance` 在类外实际存储为 `_BankAccount__balance`，直接访问 `obj.__balance` 会报 `AttributeError`。

官方文档：https://docs.python.org/zh-cn/3/tutorial/classes.html#private-variables

---

### 2. `@property` getter/setter

`@property` 让方法像属性一样被访问，同时可以加入验证逻辑，是 Python 封装的推荐方式。

```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):          # getter：读取时调用
        return self._celsius

    @celsius.setter
    def celsius(self, value):   # setter：赋值时调用，可加验证
        if value < -273.15:
            raise ValueError("温度不能低于绝对零度")
        self._celsius = value

    @property
    def fahrenheit(self):       # 只读属性（无 setter）
        return self._celsius * 9/5 + 32
```

使用时像普通属性一样：`t.celsius = 100`，但实际走 setter 逻辑。

官方文档：https://docs.python.org/zh-cn/3/library/functions.html#property

---

### 3. 多态 (Polymorphism)

**多态 = 遥控器，同一个按钮控制不同设备**

```
        同一个方法名 area()
               │
    ┌──────────┼──────────┐
    ▼          ▼          ▼
┌────────┐ ┌────────┐ ┌──────────┐
│ Circle │ │  Rect  │ │ Triangle │
│area()  │ │area()  │ │ area()   │
│π r²    │ │ w × h  │ │½ × b × h│
└────────┘ └────────┘ └──────────┘
   不同的实现，统一的接口
```

多态让我们可以用统一的方式处理不同类型的对象：

```python
shapes = [Circle(5), Rectangle(3, 4), Triangle(3, 4, 5)]
for shape in shapes:
    print(shape.area())   # 每个对象调用自己的 area()，行为不同
```

官方文档：https://docs.python.org/zh-cn/3/tutorial/classes.html#inheritance

---

### 4. 鸭子类型 (Duck Typing)

> "如果它走路像鸭子，叫声像鸭子，那它就是鸭子。"

Python 不关心对象的类型，只关心对象是否有所需的方法/属性。只要对象实现了所需接口，就可以在该场景中使用。

```python
class Duck:
    def quack(self): return "嘎嘎！"

class Person:
    def quack(self): return "我在学鸭子：嘎嘎！"

def make_it_quack(duck_like):
    print(duck_like.quack())   # 不检查类型，只要有 quack() 就行

make_it_quack(Duck())    # 正常
make_it_quack(Person())  # 也正常！
```

鸭子类型是 Python 多态的核心体现，比强类型语言更灵活。

官方文档：https://docs.python.org/zh-cn/3/glossary.html#term-duck-typing

---

### 5. 常用魔术方法

魔术方法（Magic Methods / Dunder Methods）让自定义类支持 Python 内置操作符和函数。

| 魔术方法 | 触发时机 | 示例 |
|----------|----------|------|
| `__len__(self)` | `len(obj)` | 返回对象长度 |
| `__getitem__(self, key)` | `obj[key]` | 支持下标访问 |
| `__contains__(self, item)` | `item in obj` | 支持 `in` 运算符 |
| `__eq__(self, other)` | `obj == other` | 自定义相等比较 |
| `__lt__(self, other)` | `obj < other` | 自定义小于比较（配合 `functools.total_ordering` 可推导其他比较） |
| `__add__(self, other)` | `obj + other` | 自定义加法 |
| `__str__(self)` | `str(obj)` / `print(obj)` | 用户友好字符串 |
| `__repr__(self)` | `repr(obj)` | 开发者调试字符串 |

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __len__(self):
        return 2  # 二维向量有 2 个分量
```

官方文档：https://docs.python.org/zh-cn/3/reference/datamodel.html#special-method-names

---

### 6. 抽象基类 ABC (Abstract Base Class)

ABC 强制子类必须实现指定方法，否则实例化时报错。适合定义"接口规范"。

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        """子类必须实现此方法"""
        pass

    @abstractmethod
    def perimeter(self) -> float:
        pass

# Shape()  # 报错：不能实例化抽象类
# 子类必须实现 area() 和 perimeter() 才能实例化
```

ABC 结合多态使用，既保证接口统一，又允许各子类自由实现。

官方文档：https://docs.python.org/zh-cn/3/library/abc.html

---

## Demo演示

运行本周演示代码：

```bash
python demo.py
```

文件路径：`phase2/week6/demo.py`

demo.py 涵盖内容：
- 封装：`_` 和 `__` 前缀对比，`BankAccount` 示例
- `@property`：`Temperature` 类（摄氏度/华氏度互转）
- 多态：`Shape` 抽象基类 → `Circle`、`Rectangle`、`Triangle`
- 鸭子类型：不同类实现相同接口
- 魔术方法：`Vector` 类支持 `+`、`len()`、`==`、`str()`、`<`、`in`
- 综合小程序：图形计算器

---

## 本周小结

| 概念 | 关键语法 | 一句话总结 |
|------|----------|------------|
| 封装 | `_x` / `__x` | 隐藏内部细节，只暴露必要接口 |
| @property | `@property` + `@x.setter` | 用方法模拟属性，加入验证逻辑 |
| 多态 | 子类重写同名方法 | 同一接口，不同行为 |
| 鸭子类型 | 无需继承，实现方法即可 | 关注行为而非类型 |
| __len__ | `def __len__(self)` | 支持 `len(obj)` |
| __getitem__ | `def __getitem__(self, key)` | 支持 `obj[key]` |
| __contains__ | `def __contains__(self, item)` | 支持 `item in obj` |
| __eq__ | `def __eq__(self, other)` | 自定义 `==` 比较 |
| __lt__ | `def __lt__(self, other)` | 自定义 `<` 比较 |
| __add__ | `def __add__(self, other)` | 自定义 `+` 运算 |
| ABC | `class X(ABC)` + `@abstractmethod` | 强制子类实现接口 |

---

## 完成标记

- [ ] 阅读完所有核心概念
- [ ] 运行 demo.py 并理解每段代码
- [ ] 能用 `@property` 为类添加带验证的属性
- [ ] 能写出多态的图形类体系
- [ ] 完成课后练习：为 `Vector` 类添加 `__mul__`（数乘）和 `__abs__`（模长）
- [ ] 本周学习完成 ✓
