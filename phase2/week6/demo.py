# ============================================================
# Week 6 Demo: 封装、多态、魔术方法
# 运行方式: python demo.py
# ============================================================

import math
from abc import ABC, abstractmethod
from functools import total_ordering

# ============================================================
# 第一部分：封装 —— _ 和 __ 前缀
# ============================================================
print("=" * 55)
print("第一部分：封装 —— _ 和 __ 前缀")
print("=" * 55)


class BankAccount:
    """银行账户：演示封装的三种属性访问级别"""

    def __init__(self, owner: str, balance: float):
        self.owner = owner          # 公开属性，任何地方可访问
        self._log = []              # 受保护属性（约定内部使用）
        self.__balance = balance    # 私有属性（名称改写保护）

    def deposit(self, amount: float):
        """存款：通过方法暴露操作接口"""
        if amount <= 0:
            print(f"  存款金额必须大于0")
            return
        self.__balance += amount
        self._log.append(f"存入 {amount:.2f} 元")
        print(f"  存款成功，当前余额：{self.__balance:.2f} 元")

    def withdraw(self, amount: float):
        """取款"""
        if amount <= 0:
            print(f"  取款金额必须大于0")
            return
        if amount > self.__balance:
            print(f"  余额不足，当前余额：{self.__balance:.2f} 元")
            return
        self.__balance -= amount
        self._log.append(f"取出 {amount:.2f} 元")
        print(f"  取款成功，当前余额：{self.__balance:.2f} 元")

    def get_balance(self) -> float:
        """通过方法安全地读取余额"""
        return self.__balance

    def show_log(self):
        print(f"  [{self.owner}] 交易记录：{self._log}")


account = BankAccount("张三", 1000.0)
print(f"账户所有人（公开）：{account.owner}")
account.deposit(500)
account.withdraw(200)
account.withdraw(2000)
account.show_log()
print(f"当前余额（通过方法）：{account.get_balance():.2f} 元")

# 名称改写演示
print(f"\n私有属性实际存储名：{[k for k in account.__dict__ if 'balance' in k]}")
# account.__balance  # 这行会报 AttributeError
print(f"通过改写后的名称访问（不推荐）：{account._BankAccount__balance:.2f}")

# ============================================================
# 第二部分：@property —— Temperature 类
# ============================================================
print()
print("=" * 55)
print("第二部分：@property —— 温度转换器")
print("=" * 55)


class Temperature:
    """温度类：演示 @property getter/setter"""

    ABSOLUTE_ZERO = -273.15  # 绝对零度（类属性）

    def __init__(self, celsius: float = 0.0):
        self.celsius = celsius  # 走 setter，触发验证

    @property
    def celsius(self) -> float:
        """getter：读取摄氏度"""
        return self._celsius

    @celsius.setter
    def celsius(self, value: float):
        """setter：设置摄氏度，带验证"""
        if value < self.ABSOLUTE_ZERO:
            raise ValueError(f"温度不能低于绝对零度 {self.ABSOLUTE_ZERO}°C")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        """只读属性：华氏度（无 setter）"""
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value: float):
        """通过华氏度设置温度"""
        self.celsius = (value - 32) * 5 / 9  # 走 celsius setter，触发验证

    @property
    def kelvin(self) -> float:
        """只读属性：开尔文温度"""
        return self._celsius - self.ABSOLUTE_ZERO

    def __str__(self):
        return f"{self._celsius:.1f}°C / {self.fahrenheit:.1f}°F / {self.kelvin:.2f}K"

    def __repr__(self):
        return f"Temperature(celsius={self._celsius!r})"


t = Temperature(100)
print(f"沸点：{t}")

t.celsius = 0
print(f"冰点：{t}")

t.fahrenheit = 98.6
print(f"体温（通过华氏度设置）：{t}")

# 验证：低于绝对零度会报错
try:
    t.celsius = -300
except ValueError as e:
    print(f"验证生效：{e}")

# ============================================================
# 第三部分：多态 —— Shape 抽象基类
# ============================================================
print()
print("=" * 55)
print("第三部分：多态 —— 图形类体系")
print("=" * 55)


class Shape(ABC):
    """抽象基类：定义所有图形必须实现的接口"""

    @abstractmethod
    def area(self) -> float:
        """面积（子类必须实现）"""
        pass

    @abstractmethod
    def perimeter(self) -> float:
        """周长（子类必须实现）"""
        pass

    def describe(self) -> str:
        """通用方法：利用多态调用子类的 area() 和 perimeter()"""
        return (f"  {self.__class__.__name__}："
                f"面积 = {self.area():.2f}，周长 = {self.perimeter():.2f}")


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius

    def __str__(self):
        return f"圆形（半径={self.radius}）"


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"矩形（{self.width} × {self.height}）"


class Triangle(Shape):
    def __init__(self, a: float, b: float, c: float):
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("三边不能构成三角形")
        self.a, self.b, self.c = a, b, c

    def area(self) -> float:
        # 海伦公式
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self) -> float:
        return self.a + self.b + self.c

    def __str__(self):
        return f"三角形（{self.a}, {self.b}, {self.c}）"


# 尝试实例化抽象类
try:
    s = Shape()
except TypeError as e:
    print(f"抽象类不能实例化：{e}")

# 多态：用统一接口处理不同图形
shapes: list[Shape] = [
    Circle(5),
    Rectangle(4, 6),
    Triangle(3, 4, 5),
]

print("\n多态演示——同一接口，不同行为：")
for shape in shapes:
    print(shape.describe())

# 多态排序：按面积从小到大
shapes.sort(key=lambda s: s.area())
print("\n按面积排序后：")
for shape in shapes:
    print(f"  {shape}  面积={shape.area():.2f}")

# ============================================================
# 第四部分：鸭子类型
# ============================================================
print()
print("=" * 55)
print("第四部分：鸭子类型")
print("=" * 55)


class Duck:
    def quack(self):
        return "嘎嘎！（真鸭子）"

    def walk(self):
        return "摇摇摆摆地走"


class Person:
    def quack(self):
        return "嘎嘎！（我在学鸭子）"

    def walk(self):
        return "用两条腿走路"


class RubberDuck:
    def quack(self):
        return "吱吱！（橡皮鸭）"

    def walk(self):
        return "不会走路，只会漂"


def make_it_quack(duck_like):
    """鸭子类型：不检查类型，只要有 quack() 方法就行"""
    print(f"  {duck_like.__class__.__name__}: {duck_like.quack()}")


print("鸭子类型——不关心类型，只关心行为：")
for obj in [Duck(), Person(), RubberDuck()]:
    make_it_quack(obj)

# 文件对象的鸭子类型：任何有 read() 方法的对象都可以当文件用
import io

def read_data(file_like):
    """接受任何有 read() 方法的对象"""
    return file_like.read()

fake_file = io.StringIO("这是内存中的'文件'内容")
print(f"\n内存文件鸭子类型：{read_data(fake_file)!r}")

# ============================================================
# 第五部分：魔术方法 —— Vector 类
# ============================================================
print()
print("=" * 55)
print("第五部分：魔术方法 —— Vector 向量类")
print("=" * 55)


@total_ordering  # 自动推导 <=, >, >= 等比较方法（只需实现 __eq__ 和 __lt__）
class Vector:
    """二维向量：演示常用魔术方法"""

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    # ---------- 字符串表示 ----------
    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector(x={self.x!r}, y={self.y!r})"

    # ---------- 算术运算 ----------
    def __add__(self, other: "Vector") -> "Vector":
        """支持 v1 + v2"""
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector") -> "Vector":
        """支持 v1 - v2"""
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: float) -> "Vector":
        """支持 v * 数字（数乘）"""
        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar: float) -> "Vector":
        """支持 数字 * v（反向数乘）"""
        return self.__mul__(scalar)

    def __neg__(self) -> "Vector":
        """支持 -v（取反）"""
        return Vector(-self.x, -self.y)

    # ---------- 比较运算 ----------
    def __eq__(self, other: object) -> bool:
        """支持 v1 == v2"""
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __lt__(self, other: "Vector") -> bool:
        """支持 v1 < v2（按模长比较），配合 @total_ordering 推导其他比较"""
        return abs(self) < abs(other)

    # ---------- 容器协议 ----------
    def __len__(self) -> int:
        """支持 len(v)，返回维度数"""
        return 2

    def __getitem__(self, index: int) -> float:
        """支持 v[0], v[1] 下标访问"""
        if index == 0:
            return self.x
        elif index == 1:
            return self.y
        raise IndexError(f"Vector 只有 2 个分量，索引 {index} 越界")

    def __contains__(self, value: float) -> bool:
        """支持 value in v"""
        return value == self.x or value == self.y

    # ---------- 其他 ----------
    def __abs__(self) -> float:
        """支持 abs(v)，返回模长"""
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def __bool__(self) -> bool:
        """支持 bool(v)，零向量为 False"""
        return self.x != 0 or self.y != 0

    def dot(self, other: "Vector") -> float:
        """点积（普通方法）"""
        return self.x * other.x + self.y * other.y


v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(f"v1 = {v1}")
print(f"v2 = {v2}")
print(f"v1 + v2 = {v1 + v2}")
print(f"v1 - v2 = {v1 - v2}")
print(f"v1 * 2  = {v1 * 2}")
print(f"3 * v2  = {3 * v2}")
print(f"-v1     = {-v1}")
print(f"abs(v1) = {abs(v1):.2f}  （模长）")
print(f"len(v1) = {len(v1)}  （维度）")
print(f"v1[0]   = {v1[0]}，v1[1] = {v1[1]}")
print(f"3 in v1 = {3 in v1}，5 in v1 = {5 in v1}")
print(f"v1 == Vector(3,4) = {v1 == Vector(3, 4)}")
print(f"v1 == v2          = {v1 == v2}")
print(f"v1 > v2  = {v1 > v2}  （按模长比较）")
print(f"v1 < v2  = {v1 < v2}")
print(f"v1 · v2 = {v1.dot(v2)}  （点积）")
print(f"bool(v1) = {bool(v1)}，bool(Vector(0,0)) = {bool(Vector(0, 0))}")

# 支持排序（因为实现了 __lt__）
vectors = [Vector(5, 0), Vector(1, 1), Vector(3, 4), Vector(0, 2)]
vectors.sort()
print(f"\n向量按模长排序：{[str(v) for v in vectors]}")

# ============================================================
# 第六部分：综合小程序 —— 图形计算器
# ============================================================
print()
print("=" * 55)
print("第六部分：综合小程序 —— 图形计算器")
print("=" * 55)


class ShapeCalculator:
    """图形计算器：演示封装 + 多态 + 魔术方法的综合应用"""

    def __init__(self):
        self._shapes: list[Shape] = []  # 封装：用 _ 保护内部列表

    def add(self, shape: Shape):
        """添加图形（鸭子类型：只要有 area() 和 perimeter() 就行）"""
        self._shapes.append(shape)
        print(f"  已添加：{shape}")

    def __len__(self) -> int:
        """支持 len(calculator)"""
        return len(self._shapes)

    def __getitem__(self, index: int) -> Shape:
        """支持 calculator[i]"""
        return self._shapes[index]

    def __contains__(self, shape: Shape) -> bool:
        """支持 shape in calculator"""
        return shape in self._shapes

    def total_area(self) -> float:
        """多态：统一调用各图形的 area()"""
        return sum(s.area() for s in self._shapes)

    def total_perimeter(self) -> float:
        """多态：统一调用各图形的 perimeter()"""
        return sum(s.perimeter() for s in self._shapes)

    def largest(self) -> Shape:
        """返回面积最大的图形"""
        return max(self._shapes, key=lambda s: s.area())

    def smallest(self) -> Shape:
        """返回面积最小的图形"""
        return min(self._shapes, key=lambda s: s.area())

    def report(self):
        """生成报告"""
        print(f"\n  图形计算器报告（共 {len(self)} 个图形）：")
        print(f"  {'图形':<20} {'面积':>10} {'周长':>10}")
        print(f"  {'-'*42}")
        for shape in self._shapes:
            print(f"  {str(shape):<20} {shape.area():>10.2f} {shape.perimeter():>10.2f}")
        print(f"  {'-'*42}")
        print(f"  {'合计':<20} {self.total_area():>10.2f} {self.total_perimeter():>10.2f}")
        print(f"\n  面积最大：{self.largest()}")
        print(f"  面积最小：{self.smallest()}")


calc = ShapeCalculator()
print("添加图形：")
calc.add(Circle(3))
calc.add(Rectangle(5, 8))
calc.add(Triangle(6, 8, 10))
calc.add(Circle(1.5))
calc.add(Rectangle(2, 3))

calc.report()

# 演示魔术方法
print(f"\n计算器中共有 {len(calc)} 个图形")
print(f"第一个图形：{calc[0]}")
c = Circle(3)
calc.add(c)
print(f"Circle(3) in calc = {c in calc}")

print("\n本周 Demo 运行完毕！")
