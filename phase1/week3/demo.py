# ============================================================
# Week 3 Demo：列表、元组、字典、集合
# 运行方式：python demo.py
# ============================================================

print("=" * 50)
print("  Week 3 Demo：内置数据结构")
print("=" * 50)

# ------------------------------------------------------------
# 1. list（列表）
# ------------------------------------------------------------
print("\n--- 1. list 列表 ---")

fruits = ["苹果", "香蕉", "橙子", "葡萄"]
print(f"原始列表: {fruits}")
print(f"第一个: {fruits[0]}, 最后一个: {fruits[-1]}")
print(f"切片[1:3]: {fruits[1:3]}")
print(f"反转: {fruits[::-1]}")

fruits.append("芒果")
fruits.insert(1, "草莓")
fruits.remove("香蕉")
print(f"增删后: {fruits}")
print(f"排序后: {sorted(fruits)}")

# ------------------------------------------------------------
# 2. tuple（元组）
# ------------------------------------------------------------
print("\n--- 2. tuple 元组 ---")

point = (3, 4)
rgb_red = (255, 0, 0)

# 解包
x, y = point
print(f"坐标点: {point} → x={x}, y={y}")

# 计算距离（勾股定理）
distance = (x**2 + y**2) ** 0.5
print(f"到原点距离: {distance:.2f}")

# 元组不可修改
try:
    point[0] = 10
except TypeError as e:
    print(f"元组不可修改: {e}")

# 函数返回多值（本质是 tuple）
def get_stats(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

data = [4, 7, 2, 9, 1, 5]
lo, hi, avg = get_stats(data)
print(f"\n数据 {data}")
print(f"最小={lo}, 最大={hi}, 平均={avg:.1f}")

# ------------------------------------------------------------
# 3. dict（字典）
# ------------------------------------------------------------
print("\n--- 3. dict 字典 ---")

contacts = {
    "Alice": "138-0000-1111",
    "Bob":   "139-0000-2222",
    "Carol": "137-0000-3333",
}

print("通讯录:")
for name, phone in contacts.items():
    print(f"  {name}: {phone}")

# 安全访问
print(f"\n查找 Alice: {contacts.get('Alice', '未找到')}")
print(f"查找 Dave:  {contacts.get('Dave', '未找到')}")

# 统计词频
sentence = "the quick brown fox jumps over the lazy dog the fox"
word_count = {}
for word in sentence.split():
    word_count[word] = word_count.get(word, 0) + 1

print(f"\n词频统计（前5）:")
sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
for word, count in sorted_words[:5]:
    print(f"  '{word}': {count}次")

# ------------------------------------------------------------
# 4. set（集合）
# ------------------------------------------------------------
print("\n--- 4. set 集合 ---")

# 自动去重
raw = [1, 2, 2, 3, 3, 3, 4]
unique = set(raw)
print(f"原始: {raw} → 去重: {unique}")

# 集合运算
python_fans = {"Alice", "Bob", "Carol", "Dave"}
java_fans   = {"Bob", "Dave", "Eve", "Frank"}

print(f"\nPython爱好者: {python_fans}")
print(f"Java爱好者:   {java_fans}")
print(f"两者都喜欢:   {python_fans & java_fans}")
print(f"至少喜欢一个: {python_fans | java_fans}")
print(f"只喜欢Python: {python_fans - java_fans}")

# ------------------------------------------------------------
# 5. 推导式
# ------------------------------------------------------------
print("\n--- 5. 推导式 ---")

# 列表推导式
squares = [x**2 for x in range(1, 8)]
print(f"平方数: {squares}")

evens = [x for x in range(20) if x % 2 == 0]
print(f"偶数:   {evens}")

# 字典推导式
word_len = {w: len(w) for w in ["apple", "banana", "cherry", "date"]}
print(f"词长:   {word_len}")

# 集合推导式
unique_lens = {len(w) for w in ["hi", "hello", "hey", "howdy"]}
print(f"不重复的词长: {unique_lens}")

# ------------------------------------------------------------
# 6. 综合小程序：学生信息管理
# ------------------------------------------------------------
print("\n--- 6. 学生信息管理 ---")

# 学生数据：列表套字典
students = [
    {"name": "Alice", "scores": [88, 92, 79, 95]},
    {"name": "Bob",   "scores": [72, 68, 85, 77]},
    {"name": "Carol", "scores": [95, 98, 92, 99]},
    {"name": "Dave",  "scores": [60, 55, 70, 65]},
]

def analyze_student(student):
    """计算学生的平均分和等级"""
    scores = student["scores"]
    avg = sum(scores) / len(scores)
    if avg >= 90:
        grade = "A"
    elif avg >= 80:
        grade = "B"
    elif avg >= 70:
        grade = "C"
    else:
        grade = "D"
    return avg, grade

print(f"{'姓名':<8} {'各科成绩':<25} {'平均分':<8} {'等级'}")
print("-" * 55)
for s in students:
    avg, grade = analyze_student(s)
    scores_str = str(s["scores"])
    print(f"{s['name']:<8} {scores_str:<25} {avg:<8.1f} {grade}")

# 找出最高分学生
best = max(students, key=lambda s: sum(s["scores"]) / len(s["scores"]))
print(f"\n最优学生: {best['name']}")

# 所有出现过的分数（去重）
all_scores = {score for s in students for score in s["scores"]}
print(f"出现过的分数（共{len(all_scores)}个不同值）: {sorted(all_scores)}")

print("\n" + "=" * 50)
print("  Week 3 Demo 运行完毕！")
print("=" * 50)
