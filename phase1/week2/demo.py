# ============================================================
# Week 2 Demo：条件语句、循环、函数基础
# 运行方式：python demo.py
# ============================================================

import random

print("=" * 50)
print("  Week 2 Demo：控制流与函数")
print("=" * 50)

# ------------------------------------------------------------
# 1. if/elif/else
# ------------------------------------------------------------
print("\n--- 1. 条件语句 ---")

def get_grade(score):
    """根据分数返回等级"""
    if score >= 90:
        return "A（优秀）"
    elif score >= 80:
        return "B（良好）"
    elif score >= 70:
        return "C（中等）"
    elif score >= 60:
        return "D（及格）"
    else:
        return "F（不及格）"

for s in [95, 82, 73, 61, 45]:
    print(f"  分数 {s} → {get_grade(s)}")

# ------------------------------------------------------------
# 2. for 循环 + range()
# ------------------------------------------------------------
print("\n--- 2. for 循环 ---")

# 累加求和
total = 0
for i in range(1, 11):   # 1 到 10
    total += i
print(f"  1+2+...+10 = {total}")

# 遍历列表
languages = ["Python", "Java", "Go", "Rust"]
print("  编程语言列表:")
for idx, lang in enumerate(languages, start=1):
    print(f"    {idx}. {lang}")

# ------------------------------------------------------------
# 3. while 循环 + break/continue
# ------------------------------------------------------------
print("\n--- 3. while / break / continue ---")

# 找第一个能被 7 整除的数（从 50 开始）
n = 50
while True:
    if n % 7 == 0:
        print(f"  第一个 ≥50 且能被7整除的数: {n}")
        break
    n += 1

# continue：打印 1-10 中的奇数
print("  1-10 中的奇数:", end=" ")
for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i, end=" ")
print()

# ------------------------------------------------------------
# 4. 函数定义与调用
# ------------------------------------------------------------
print("\n--- 4. 函数 ---")

def celsius_to_fahrenheit(c):
    """摄氏度转华氏度"""
    return c * 9 / 5 + 32

def is_prime(n):
    """判断是否为质数"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# 温度转换
for temp in [0, 20, 37, 100]:
    f = celsius_to_fahrenheit(temp)
    print(f"  {temp}°C = {f:.1f}°F")

# 质数检测
primes = [x for x in range(2, 30) if is_prime(x)]
print(f"\n  30以内的质数: {primes}")

# 多返回值
def min_max(numbers):
    """返回列表的最小值和最大值"""
    return min(numbers), max(numbers)

data = [3, 1, 4, 1, 5, 9, 2, 6]
lo, hi = min_max(data)
print(f"\n  数据: {data}")
print(f"  最小值: {lo}, 最大值: {hi}")

# ------------------------------------------------------------
# 5. 综合小游戏：猜数字
# ------------------------------------------------------------
print("\n--- 5. 猜数字小游戏（自动演示）---")

def play_guess_game(secret, max_tries=6):
    """
    猜数字游戏（演示模式：自动用二分法猜）
    secret: 目标数字 (1-100)
    """
    print(f"  [游戏开始] 目标范围 1-100，最多猜 {max_tries} 次")
    low, high = 1, 100

    for attempt in range(1, max_tries + 1):
        guess = (low + high) // 2   # 二分猜测
        print(f"  第{attempt}次猜: {guess}", end="  →  ")

        if guess == secret:
            print(f"猜对了！用了 {attempt} 次")
            return True
        elif guess < secret:
            print("太小了")
            low = guess + 1
        else:
            print("太大了")
            high = guess - 1

    print(f"  游戏结束，答案是 {secret}")
    return False

secret_number = random.randint(1, 100)
play_guess_game(secret_number)

print("\n" + "=" * 50)
print("  Week 2 Demo 运行完毕！")
print("=" * 50)
