"""
Week 8 Demo — 迭代器、生成器、装饰器
涵盖：自定义迭代器、生成器函数、生成器表达式、装饰器、functools.wraps、map/filter/zip/enumerate
以及综合小项目：数据处理流水线
"""

import time
import sys
import functools

SEP = "=" * 55


# ─────────────────────────────────────────────
# 1. 自定义迭代器类
# ─────────────────────────────────────────────
print(SEP)
print("【1】自定义迭代器 — __iter__ / __next__")
print(SEP)

class CountDown:
    """从 start 倒数到 1 的迭代器。"""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        # 迭代器返回自身
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        val = self.current
        self.current -= 1
        return val

countdown = CountDown(5)
print("倒计时：", end="")
for n in countdown:
    print(n, end=" ")
print()

# 手动使用 iter() / next()
it = iter(CountDown(3))
print(f"next: {next(it)}")
print(f"next: {next(it)}")
print(f"next: {next(it)}")
print(f"next(默认值): {next(it, '已结束')}")


# ─────────────────────────────────────────────
# 2. 生成器函数 — yield（斐波那契数列）
# ─────────────────────────────────────────────
print()
print(SEP)
print("【2】生成器函数 — yield（斐波那契数列）")
print(SEP)

def fibonacci(limit):
    """生成不超过 limit 的斐波那契数列。"""
    a, b = 0, 1
    while a <= limit:
        yield a          # 暂停，返回当前值
        a, b = b, a + b  # 下次 next() 从这里继续

print("斐波那契数列（≤ 100）：", end="")
for n in fibonacci(100):
    print(n, end=" ")
print()

# 生成器是惰性的：只有被消费时才计算
gen = fibonacci(50)
print(f"生成器对象类型：{type(gen)}")
print(f"前 4 个值：{next(gen)}, {next(gen)}, {next(gen)}, {next(gen)}")


# ─────────────────────────────────────────────
# 3. 生成器表达式 vs 列表推导式（内存对比）
# ─────────────────────────────────────────────
print()
print(SEP)
print("【3】生成器表达式 vs 列表推导式 — 内存对比")
print(SEP)

N = 100_000

# 列表推导式：立即分配全部内存
squares_list = [x ** 2 for x in range(N)]
list_size = sys.getsizeof(squares_list)

# 生成器表达式：惰性求值，几乎不占内存
squares_gen = (x ** 2 for x in range(N))
gen_size = sys.getsizeof(squares_gen)

print(f"列表推导式 [{N} 个元素] 占用内存：{list_size:,} 字节")
print(f"生成器表达式 [{N} 个元素] 占用内存：{gen_size:,} 字节")
print(f"内存比例：列表是生成器的 {list_size // gen_size} 倍")
print("结论：数据量大且只需遍历一次时，优先使用生成器表达式")

# 两者结果相同
total_list = sum(squares_list)
total_gen = sum(x ** 2 for x in range(N))
print(f"两者求和结果相同：{total_list == total_gen}")


# ─────────────────────────────────────────────
# 4. 简单装饰器 — 计时装饰器
# ─────────────────────────────────────────────
print()
print(SEP)
print("【4】装饰器 — 计时装饰器")
print(SEP)

def timer(func):
    """记录函数执行时间的装饰器。"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[计时] {func.__name__}() 执行耗时：{elapsed:.6f} 秒")
        return result
    return wrapper

@timer
def slow_sum(n):
    """计算 1 到 n 的累加和。"""
    total = 0
    for i in range(n):
        total += i
    return total

result = slow_sum(500_000)
print(f"slow_sum(500000) = {result}")
print(f"函数名保留正确：{slow_sum.__name__}")
print(f"文档字符串保留：{slow_sum.__doc__}")


# ─────────────────────────────────────────────
# 5. 带参数的装饰器 — 重试装饰器
# ─────────────────────────────────────────────
print()
print(SEP)
print("【5】带参数的装饰器 — 重试装饰器")
print(SEP)

def retry(times=3, delay=0.1):
    """失败时自动重试的装饰器。"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_error = e
                    print(f"  第 {attempt} 次尝试失败：{e}，{'重试中...' if attempt < times else '已达最大重试次数'}")
                    if attempt < times:
                        time.sleep(delay)
            raise last_error
        return wrapper
    return decorator

# 模拟一个不稳定的函数
_call_count = 0

@retry(times=3, delay=0)
def unstable_task():
    """模拟前两次失败、第三次成功的任务。"""
    global _call_count
    _call_count += 1
    if _call_count < 3:
        raise ConnectionError(f"连接超时（第 {_call_count} 次）")
    return "任务成功！"

print("执行不稳定任务：")
output = unstable_task()
print(f"最终结果：{output}")


# ─────────────────────────────────────────────
# 6. functools.wraps 的作用演示
# ─────────────────────────────────────────────
print()
print(SEP)
print("【6】functools.wraps — 保留函数元信息")
print(SEP)

def without_wraps(func):
    """不使用 wraps 的装饰器。"""
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

def with_wraps(func):
    """使用 wraps 的装饰器。"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

def original():
    """这是原始函数的文档字符串。"""
    pass

decorated_bad = without_wraps(original)
decorated_good = with_wraps(original)

print(f"不使用 wraps — __name__: '{decorated_bad.__name__}', __doc__: '{decorated_bad.__doc__}'")
print(f"使用 wraps   — __name__: '{decorated_good.__name__}', __doc__: '{decorated_good.__doc__}'")
print("结论：始终在装饰器内部使用 @functools.wraps(func)")


# ─────────────────────────────────────────────
# 7. 内置高阶函数：map / filter / zip / enumerate
# ─────────────────────────────────────────────
print()
print(SEP)
print("【7】内置高阶函数：map / filter / zip / enumerate")
print(SEP)

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# map — 映射：每个元素乘以 2
doubled = list(map(lambda x: x * 2, nums))
print(f"map（每个元素×2）：{doubled}")

# filter — 过滤：只保留偶数
evens = list(filter(lambda x: x % 2 == 0, nums))
print(f"filter（只保留偶数）：{evens}")

# zip — 并行迭代
names = ["张三", "李四", "王五", "赵六"]
scores = [88, 92, 75, 96]
ranks = range(1, len(names) + 1)

print("\n成绩排名：")
for rank, name, score in zip(ranks, names, scores):
    print(f"  第 {rank} 名：{name}  {score} 分")

# enumerate — 带索引迭代
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
print("\n水果清单（从 1 开始编号）：")
for i, fruit in enumerate(fruits, start=1):
    print(f"  {i}. {fruit}")

# 组合使用：找出成绩 >= 90 的学生及其排名
print("\n成绩 ≥ 90 的学生：")
top_students = [(name, score) for name, score in zip(names, scores) if score >= 90]
for name, score in top_students:
    print(f"  {name}：{score} 分")


# ─────────────────────────────────────────────
# 综合 Demo：数据处理流水线
# ─────────────────────────────────────────────
print()
print(SEP)
print("【综合】数据处理流水线 — 生成器 + map/filter 惰性处理")
print(SEP)

# 模拟原始数据集（学生成绩记录）
raw_data = [
    "张三,数学,88",
    "李四,英语,92",
    "王五,数学,61",
    "赵六,物理,78",
    "陈七,英语,55",
    "林八,数学,95",
    "吴九,物理,83",
    "郑十,英语,70",
    "",                  # 模拟空行（脏数据）
    "  ",               # 模拟空白行
]

def read_records(data):
    """生成器：逐行读取原始数据，跳过空行。"""
    for line in data:
        line = line.strip()
        if line:
            yield line

def parse_record(line):
    """将 '姓名,科目,分数' 解析为字典。"""
    parts = line.split(",")
    if len(parts) != 3:
        return None
    name, subject, score_str = parts
    try:
        return {"姓名": name, "科目": subject, "分数": int(score_str)}
    except ValueError:
        return None

def is_valid(record):
    """过滤掉解析失败的记录。"""
    return record is not None

def is_passing(record):
    """只保留及格（≥ 60 分）的记录。"""
    return record["分数"] >= 60

def format_record(record):
    """格式化输出字符串。"""
    grade = "优秀" if record["分数"] >= 90 else "良好" if record["分数"] >= 75 else "及格"
    return f"{record['姓名']:4s} | {record['科目']:4s} | {record['分数']:3d} 分 | {grade}"

# 构建惰性流水线（每一步都是生成器，数据按需流动）
pipeline = read_records(raw_data)                          # 步骤1：读取
pipeline = map(parse_record, pipeline)                     # 步骤2：解析
pipeline = filter(is_valid, pipeline)                      # 步骤3：过滤无效
pipeline = filter(is_passing, pipeline)                    # 步骤4：过滤不及格
pipeline = map(format_record, pipeline)                    # 步骤5：格式化

print("流水线处理结果（已过滤空行、解析失败、不及格记录）：")
print(f"{'姓名':4s} | {'科目':4s} | {'分数':5s} | 等级")
print("-" * 35)
count = 0
for record_str in pipeline:
    print(record_str)
    count += 1
print(f"\n共处理 {count} 条有效及格记录（原始数据 {len(raw_data)} 行）")
print("注意：整个流水线是惰性的，数据逐条流过，不会一次性加载全部数据到内存。")

print()
print(SEP)
print("Week 8 Demo 运行完毕！")
print(SEP)
