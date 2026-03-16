# Week5 — Classes & Objects & Inheritance

---

## 学习目标

- [ ] 理解类与实例的关系，能用类创建对象
- [ ] 掌握 `__init__` 构造方法和 `self` 的含义
- [ ] 区分实例属性与类属性
- [ ] 掌握实例方法、类方法、静态方法的区别与使用场景
- [ ] 理解继承的概念，能创建子类并复用父类代码
- [ ] 掌握方法重写（override）和 `super()` 的用法
- [ ] 了解 `__str__` / `__repr__` 魔术方法

---

## 核心概念

### 1. 类与实例 (Class & Instance)

**类 = 设计图纸，实例 = 按图纸造出的房子**

```
        ┌─────────────────────┐
        │       Class         │  ← 设计图纸（模板）
        │   Animal            │
        │  ─────────────────  │
        │  属性: name, age    │
        │  方法: speak()      │
        └──────────┬──────────┘
                   │  实例化 (instantiate)
          ┌────────┴────────┐
          ▼                 ▼
   ┌─────────────┐   ┌─────────────┐
   │  Instance 1 │   │  Instance 2 │  ← 按图纸造出的房子（对象）
   │  dog = Dog()│   │  cat = Cat()│
   │  name="旺财"│   │  name="咪咪"│
   └─────────────┘   └─────────────┘
```

- **类 (Class)**：定义对象的结构和行为的模板
- **实例 (Instance)**：由类创建的具体对象，每个实例独立存在

官方文档：https://docs.python.org/zh-cn/3/tutorial/classes.html

---

### 2. `__init__` 构造方法 & `self`

`__init__` 是类的构造方法，在创建实例时自动调用。`self` 代表当前实例本身。

```python
class Animal:
    def __init__(self, name, age):  # self 是实例自身
        self.name = name            # 给实例绑定属性
        self.age = age
```

- `self` 不是关键字，但约定俗成必须用 `self`
- `__init__` 不需要手动调用，`Animal("旺财", 3)` 时自动执行

官方文档：https://docs.python.org/zh-cn/3/reference/datamodel.html#object.__init__

---

### 3. 实例属性 vs 类属性

| 属性类型 | 定义位置 | 归属 | 访问方式 |
|----------|----------|------|----------|
| 实例属性 | `__init__` 内，`self.x = ...` | 每个实例独有 | `obj.x` |
| 类属性   | 类体内，方法外 | 所有实例共享 | `ClassName.x` 或 `obj.x` |

```python
class Animal:
    species = "动物"        # 类属性，所有实例共享

    def __init__(self, name):
        self.name = name    # 实例属性，每个实例独有
```

> 注意：通过实例修改类属性时，实际上是给该实例创建了一个同名的实例属性，不影响其他实例。

官方文档：https://docs.python.org/zh-cn/3/tutorial/classes.html#class-and-instance-variables

---

### 4. 实例方法 / 类方法 / 静态方法

| 方法类型 | 装饰器 | 第一个参数 | 能访问实例属性 | 能访问类属性 | 使用场景 |
|----------|--------|------------|----------------|--------------|----------|
| 实例方法 | 无 | `self` | ✅ | ✅ | 操作实例数据（最常用） |
| 类方法   | `@classmethod` | `cls` | ❌ | ✅ | 工厂方法、操作类属性 |
| 静态方法 | `@staticmethod` | 无 | ❌ | ❌ | 工具函数，与类相关但不依赖实例/类 |

```python
class Animal:
    count = 0

    def speak(self):           # 实例方法
        return f"{self.name} 叫了"

    @classmethod
    def get_count(cls):        # 类方法
        return cls.count

    @staticmethod
    def is_valid_age(age):     # 静态方法
        return 0 < age < 100
```

官方文档：https://docs.python.org/zh-cn/3/library/functions.html#classmethod

---

### 5. 继承 (Inheritance)

**继承 = 子类站在父类的肩膀上**

```
        ┌─────────────────┐
        │   Animal (父类) │  ← 父类 / 基类 / 超类
        │  name, age      │
        │  speak()        │
        │  eat()          │
        └────────┬────────┘
                 │  继承 (inherit)
        ┌────────┴────────┐
        ▼                 ▼
┌──────────────┐   ┌──────────────┐
│  Dog (子类)  │   │  Cat (子类)  │  ← 子类 / 派生类
│  breed       │   │  indoor      │
│  fetch()     │   │  purr()      │
│  speak() ←重写│  │  speak() ←重写│
└──────────────┘   └──────────────┘
```

- 子类自动拥有父类的所有属性和方法
- 子类可以添加新属性/方法，也可以重写父类方法
- Python 支持多重继承：`class C(A, B):`

官方文档：https://docs.python.org/zh-cn/3/tutorial/classes.html#inheritance

---

### 6. 方法重写 (Override) 和 `super()`

**重写**：子类定义与父类同名的方法，覆盖父类行为。

**`super()`**：调用父类的方法，避免重复代码。

```python
class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)   # 调用父类 __init__
        self.breed = breed            # 子类新增属性

    def speak(self):                  # 重写父类方法
        return f"{self.name} 说：汪汪！"
```

官方文档：https://docs.python.org/zh-cn/3/library/functions.html#super

---

### 7. `__str__` / `__repr__` 魔术方法

| 方法 | 触发时机 | 面向对象 | 用途 |
|------|----------|----------|------|
| `__str__` | `print(obj)` / `str(obj)` | 用户 | 友好的可读字符串 |
| `__repr__` | 交互式解释器 / `repr(obj)` | 开发者 | 精确的调试字符串，理想情况下可用于重建对象 |

```python
class Animal:
    def __str__(self):
        return f"动物：{self.name}，{self.age}岁"

    def __repr__(self):
        return f"Animal(name={self.name!r}, age={self.age!r})"
```

官方文档：https://docs.python.org/zh-cn/3/reference/datamodel.html#object.__str__

---

## Demo演示

运行本周演示代码：

```bash
python demo.py
```

文件路径：`phase2/week5/demo.py`

demo.py 涵盖内容：
- `Animal` 基类定义（`__init__`、`__str__`、`__repr__`、实例方法）
- `Dog` / `Cat` 子类（继承、重写、`super()`）
- 类属性 vs 实例属性对比
- `@classmethod` 和 `@staticmethod` 演示
- 综合小程序：宠物收容所

---

## 本周小结

| 概念 | 关键字/语法 | 一句话总结 |
|------|-------------|------------|
| 类定义 | `class MyClass:` | 创建对象的模板 |
| 构造方法 | `def __init__(self, ...)` | 实例初始化时自动调用 |
| 实例属性 | `self.x = value` | 每个实例独有的数据 |
| 类属性 | 类体内直接赋值 | 所有实例共享的数据 |
| 实例方法 | `def method(self)` | 操作实例数据的函数 |
| 类方法 | `@classmethod` + `cls` | 操作类本身的函数 |
| 静态方法 | `@staticmethod` | 与类相关的工具函数 |
| 继承 | `class Child(Parent):` | 子类复用父类代码 |
| 重写 | 子类定义同名方法 | 覆盖父类行为 |
| super() | `super().method()` | 调用父类方法 |
| __str__ | `def __str__(self)` | 用户友好的字符串表示 |
| __repr__ | `def __repr__(self)` | 开发者调试用字符串表示 |

---

## 完成标记

- [ ] 阅读完所有核心概念
- [ ] 运行 demo.py 并理解每段代码
- [ ] 能独立写出一个带继承的类体系
- [ ] 完成课后练习：设计一个 `Vehicle` → `Car` / `Bicycle` 继承体系
- [ ] 本周学习完成 ✓
