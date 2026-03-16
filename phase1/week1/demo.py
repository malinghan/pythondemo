# ============================================================
# Week 1 Demo：变量、数据类型、运算符
# 运行方式：python demo.py
# ============================================================

print("=" * 50)
print("  Week 1 Demo：Python 基础入门")
print("=" * 50)

# ------------------------------------------------------------
# 1. 变量赋值（变量 = 贴了标签的盒子）
# ------------------------------------------------------------
print("\n--- 1. 变量赋值 ---")

name = "Alice"          # str：字符串
age = 25                # int：整数
height = 1.68           # float：浮点数
is_student = True       # bool：布尔值
score = None            # None：空值

print(f"姓名: {name}")
print(f"年龄: {age}")
print(f"身高: {height}")
print(f"是否学生: {is_student}")
print(f"成绩: {score}")

# 用 type() 查看类型
print(f"\ntype(name)       = {type(name)}")
print(f"type(age)        = {type(age)}")
print(f"type(height)     = {type(height)}")
print(f"type(is_student) = {type(is_student)}")
print(f"type(score)      = {type(score)}")

# ------------------------------------------------------------
# 2. 数值类型与算术运算符
# ------------------------------------------------------------
print("\n--- 2. 算术运算符 ---")

a = 17
b = 5

print(f"{a} + {b}  = {a + b}")    # 加法
print(f"{a} - {b}  = {a - b}")    # 减法
print(f"{a} * {b}  = {a * b}")    # 乘法
print(f"{a} / {b}  = {a / b}")    # 除法（结果是 float）
print(f"{a} // {b} = {a // b}")   # 整除
print(f"{a} % {b}  = {a % b}")    # 取余
print(f"{a} ** 2   = {a ** 2}")   # 幂运算

# 注意：/ 结果始终是 float
print(f"\n10 / 2 = {10 / 2}  (类型: {type(10 / 2).__name__})")
print(f"10 // 2 = {10 // 2} (类型: {type(10 // 2).__name__})")

# ------------------------------------------------------------
# 3. 比较运算符（结果是 bool）
# ------------------------------------------------------------
print("\n--- 3. 比较运算符 ---")

x = 10
y = 20

print(f"{x} == {y}  → {x == y}")
print(f"{x} != {y}  → {x != y}")
print(f"{x} >  {y}  → {x > y}")
print(f"{x} <  {y}  → {x < y}")
print(f"{x} >= {y}  → {x >= y}")
print(f"{x} <= {y}  → {x <= y}")

# ------------------------------------------------------------
# 4. 逻辑运算符
# ------------------------------------------------------------
print("\n--- 4. 逻辑运算符 ---")

has_id = True
is_adult = age >= 18

print(f"有证件: {has_id}, 成年: {is_adult}")
print(f"能进场 (有证件 and 成年): {has_id and is_adult}")
print(f"能优惠 (学生 or 老人):    {is_student or age >= 60}")
print(f"不是学生: {not is_student}")

# ------------------------------------------------------------
# 5. 类型转换
# ------------------------------------------------------------
print("\n--- 5. 类型转换 ---")

num_str = "42"
pi_str = "3.14"

print(f'int("42")      = {int(num_str)}   类型: {type(int(num_str)).__name__}')
print(f'float("3.14")  = {float(pi_str)} 类型: {type(float(pi_str)).__name__}')
print(f'str(100)       = {str(100)!r}   类型: {type(str(100)).__name__}')
print(f'bool(0)        = {bool(0)}  类型: {type(bool(0)).__name__}')
print(f'bool(1)        = {bool(1)}  类型: {type(bool(1)).__name__}')
print(f'bool("")       = {bool("")}  (空字符串为 False)')
print(f'bool("hi")     = {bool("hi")}  (非空字符串为 True)')

# ------------------------------------------------------------
# 6. 综合小练习：计算 BMI
# ------------------------------------------------------------
print("\n--- 6. 综合练习：BMI 计算 ---")

weight = 65.0   # 体重 kg
bmi_height = 1.75  # 身高 m

bmi = weight / (bmi_height ** 2)
print(f"体重: {weight} kg，身高: {bmi_height} m")
print(f"BMI = {weight} / {bmi_height}² = {bmi:.2f}")

if bmi < 18.5:
    category = "偏瘦"
elif bmi < 24.0:
    category = "正常"
elif bmi < 28.0:
    category = "偏胖"
else:
    category = "肥胖"

print(f"BMI 分类: {category}")

print("\n" + "=" * 50)
print("  Week 1 Demo 运行完毕！")
print("=" * 50)
