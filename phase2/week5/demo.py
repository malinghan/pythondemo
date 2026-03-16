# ============================================================
# Week 5 Demo: 类与对象、继承
# 运行方式: python demo.py
# ============================================================

# ============================================================
# 第一部分：基类定义 —— Animal
# ============================================================
print("=" * 55)
print("第一部分：定义基类 Animal")
print("=" * 55)


class Animal:
    # 类属性：所有实例共享
    species = "动物"
    _count = 0  # 记录创建了多少个动物实例

    def __init__(self, name: str, age: int):
        """构造方法：创建实例时自动调用，self 代表实例本身"""
        self.name = name   # 实例属性：每个实例独有
        self.age = age
        Animal._count += 1

    # ---------- 实例方法 ----------
    def speak(self):
        """实例方法：操作实例数据，第一个参数必须是 self"""
        return f"{self.name} 发出了声音"

    def eat(self, food: str):
        return f"{self.name} 正在吃 {food}"

    def info(self):
        return f"[{self.species}] 名字：{self.name}，年龄：{self.age} 岁"

    # ---------- 类方法 ----------
    @classmethod
    def get_count(cls):
        """类方法：第一个参数是 cls（类本身），常用于工厂方法或操作类属性"""
        return f"目前共创建了 {cls._count} 个动物实例"

    @classmethod
    def from_string(cls, data: str):
        """工厂方法：从字符串 'name,age' 创建实例"""
        name, age = data.split(",")
        return cls(name.strip(), int(age.strip()))

    # ---------- 静态方法 ----------
    @staticmethod
    def is_valid_age(age: int) -> bool:
        """静态方法：与类相关但不依赖实例或类，相当于挂在类上的工具函数"""
        return 0 < age < 100

    # ---------- 魔术方法 ----------
    def __str__(self):
        """面向用户的可读字符串，print(obj) 时调用"""
        return f"🐾 {self.name}（{self.age}岁）"

    def __repr__(self):
        """面向开发者的调试字符串，理想情况下可重建对象"""
        return f"Animal(name={self.name!r}, age={self.age!r})"


# 创建实例
a1 = Animal("动物甲", 5)
print(f"str()  输出: {str(a1)}")
print(f"repr() 输出: {repr(a1)}")
print(a1.info())
print(a1.speak())
print(a1.eat("草料"))

# ============================================================
# 第二部分：类属性 vs 实例属性
# ============================================================
print()
print("=" * 55)
print("第二部分：类属性 vs 实例属性")
print("=" * 55)

a2 = Animal("动物乙", 3)
print(f"类属性 Animal.species = {Animal.species!r}")
print(f"通过实例访问类属性 a1.species = {a1.species!r}")

# 给实例单独设置同名属性，不影响类属性和其他实例
a1.species = "哺乳动物（仅a1）"
print(f"修改 a1.species 后：a1.species = {a1.species!r}")
print(f"类属性未变：Animal.species = {Animal.species!r}")
print(f"a2.species 不受影响：{a2.species!r}")

# ============================================================
# 第三部分：类方法 & 静态方法
# ============================================================
print()
print("=" * 55)
print("第三部分：类方法 & 静态方法")
print("=" * 55)

print(Animal.get_count())

# 工厂方法：从字符串创建实例
a3 = Animal.from_string("小白, 2")
print(f"工厂方法创建：{a3}")
print(Animal.get_count())

# 静态方法：不需要实例，直接用类名调用
print(f"is_valid_age(5)   = {Animal.is_valid_age(5)}")
print(f"is_valid_age(-1)  = {Animal.is_valid_age(-1)}")
print(f"is_valid_age(200) = {Animal.is_valid_age(200)}")

# ============================================================
# 第四部分：继承 —— Dog 和 Cat 继承自 Animal
# ============================================================
print()
print("=" * 55)
print("第四部分：继承 —— Dog & Cat")
print("=" * 55)


class Dog(Animal):
    """Dog 继承自 Animal，新增 breed 属性，重写 speak()"""

    species = "犬科"  # 覆盖父类类属性

    def __init__(self, name: str, age: int, breed: str):
        super().__init__(name, age)   # 调用父类 __init__，避免重复代码
        self.breed = breed            # 子类新增实例属性

    def speak(self):
        """重写父类方法：覆盖父类行为"""
        return f"{self.name} 说：汪汪！🐶"

    def fetch(self, item: str):
        """子类新增方法"""
        return f"{self.name} 飞奔去捡 {item}！"

    def __str__(self):
        return f"🐶 {self.name}（{self.age}岁，{self.breed}）"

    def __repr__(self):
        return f"Dog(name={self.name!r}, age={self.age!r}, breed={self.breed!r})"


class Cat(Animal):
    """Cat 继承自 Animal，新增 indoor 属性，重写 speak()"""

    species = "猫科"

    def __init__(self, name: str, age: int, indoor: bool = True):
        super().__init__(name, age)
        self.indoor = indoor

    def speak(self):
        return f"{self.name} 说：喵喵～🐱"

    def purr(self):
        return f"{self.name} 发出呼噜声...♪"

    def __str__(self):
        indoor_str = "室内猫" if self.indoor else "室外猫"
        return f"🐱 {self.name}（{self.age}岁，{indoor_str}）"

    def __repr__(self):
        return f"Cat(name={self.name!r}, age={self.age!r}, indoor={self.indoor!r})"


dog = Dog("旺财", 3, "金毛")
cat = Cat("咪咪", 2, indoor=True)

print(f"dog: {dog}")
print(f"cat: {cat}")
print(dog.speak())
print(cat.speak())
print(dog.fetch("飞盘"))
print(cat.purr())

# 继承自父类的方法仍然可用
print(dog.eat("狗粮"))
print(cat.eat("猫罐头"))
print(dog.info())
print(cat.info())

# isinstance 检查继承关系
print(f"\nisinstance(dog, Dog)    = {isinstance(dog, Dog)}")
print(f"isinstance(dog, Animal) = {isinstance(dog, Animal)}")
print(f"isinstance(cat, Dog)    = {isinstance(cat, Dog)}")

# ============================================================
# 第五部分：super() 详解
# ============================================================
print()
print("=" * 55)
print("第五部分：super() 详解")
print("=" * 55)


class GuideDog(Dog):
    """导盲犬，继承自 Dog（多层继承）"""

    def __init__(self, name: str, age: int, breed: str, owner: str):
        super().__init__(name, age, breed)  # 调用 Dog.__init__
        self.owner = owner

    def speak(self):
        # 先调用父类方法，再追加自己的行为
        base = super().speak()
        return f"{base}（导盲犬，主人：{self.owner}）"

    def __str__(self):
        return f"🦮 {self.name}（导盲犬，主人：{self.owner}）"


guide = GuideDog("小黄", 4, "拉布拉多", "张先生")
print(guide)
print(guide.speak())
print(guide.fetch("报纸"))  # 继承自 Dog

# MRO（方法解析顺序）
print(f"\nGuideDog MRO: {[c.__name__ for c in GuideDog.__mro__]}")

# ============================================================
# 第六部分：__str__ / __repr__ 对比
# ============================================================
print()
print("=" * 55)
print("第六部分：__str__ vs __repr__")
print("=" * 55)

animals = [dog, cat, guide]
print("print() 调用 __str__：")
for a in animals:
    print(f"  {a}")

print("\nrepr() 调用 __repr__：")
for a in animals:
    print(f"  {repr(a)}")

# ============================================================
# 第七部分：综合小程序 —— 宠物收容所
# ============================================================
print()
print("=" * 55)
print("第七部分：综合小程序 —— 宠物收容所")
print("=" * 55)


class PetShelter:
    """宠物收容所：管理多个宠物"""

    def __init__(self, shelter_name: str):
        self.shelter_name = shelter_name
        self._pets: list[Animal] = []

    def admit(self, pet: Animal):
        """收容一只宠物"""
        self._pets.append(pet)
        print(f"  [{self.shelter_name}] 收容了新成员：{pet}")

    def release(self, name: str):
        """领养一只宠物"""
        for i, pet in enumerate(self._pets):
            if pet.name == name:
                self._pets.pop(i)
                print(f"  [{self.shelter_name}] {pet} 已被领养，祝它幸福！")
                return
        print(f"  [{self.shelter_name}] 未找到名叫 {name!r} 的宠物")

    def roll_call(self):
        """点名：让所有宠物叫一声"""
        print(f"\n  [{self.shelter_name}] 点名开始，共 {len(self._pets)} 只宠物：")
        for pet in self._pets:
            print(f"    {pet.speak()}")

    def show_all(self):
        """展示所有宠物信息"""
        print(f"\n  [{self.shelter_name}] 在册宠物列表：")
        if not self._pets:
            print("    （暂无宠物）")
        for pet in self._pets:
            print(f"    {pet}")

    @classmethod
    def from_list(cls, name: str, pets: list[Animal]):
        """工厂方法：从列表批量创建收容所"""
        shelter = cls(name)
        for pet in pets:
            shelter._pets.append(pet)
        return shelter


# 创建收容所
shelter = PetShelter("阳光宠物收容所")

# 收容宠物
shelter.admit(Dog("豆豆", 1, "柴犬"))
shelter.admit(Cat("花花", 3, indoor=False))
shelter.admit(Dog("大黄", 5, "中华田园犬"))
shelter.admit(Cat("雪球", 2))
shelter.admit(GuideDog("小白", 4, "拉布拉多", "李女士"))

# 展示所有宠物
shelter.show_all()

# 点名
shelter.roll_call()

# 领养
print()
shelter.release("花花")
shelter.release("不存在的猫")

# 再次展示
shelter.show_all()

print()
print(Animal.get_count())
print("\n本周 Demo 运行完毕！")
