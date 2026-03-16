# ============================================================
# Week 10 Demo：异步编程 asyncio & async/await
# 运行方式：python demo.py
# ============================================================

import asyncio
import time
import random
from concurrent.futures import ThreadPoolExecutor


# ============================================================
# Section 1: 第一个协程
# ============================================================

async def hello(name: str, delay: float) -> str:
    """一个简单的协程：等待 delay 秒后打招呼"""
    print(f"  [{name}] 开始，准备等待 {delay}s ...")
    await asyncio.sleep(delay)          # 异步等待，让出控制权
    print(f"  [{name}] 等待结束，打招呼！")
    return f"Hello from {name}"


async def section1():
    print("\n--- Section 1: 第一个协程 ---")

    # 调用 async def 只返回协程对象，不会执行
    coro = hello("demo", 0.1)
    print(f"  调用 hello() 得到: {coro}")   # <coroutine object ...>
    # 必须 await 或交给事件循环才会执行
    result = await coro
    print(f"  协程返回值: {result}")

    # 对比：await asyncio.sleep() vs time.sleep()
    print("\n  [对比] await asyncio.sleep(0.1) — 不阻塞事件循环")
    t0 = time.perf_counter()
    await asyncio.sleep(0.1)
    print(f"  耗时: {time.perf_counter() - t0:.3f}s（事件循环可在此期间处理其他协程）")

    print("\n  [对比] time.sleep(0.1) — 阻塞整个线程！")
    t0 = time.perf_counter()
    time.sleep(0.1)
    print(f"  耗时: {time.perf_counter() - t0:.3f}s（事件循环被完全阻塞）")


# ============================================================
# Section 2: 同步 vs 异步对比
# ============================================================

async def task(name: str, duration: float) -> str:
    """模拟一个耗时 IO 任务"""
    await asyncio.sleep(duration)
    return f"{name} 完成"


async def section2():
    print("\n--- Section 2: 同步 vs 异步对比 ---")

    durations = [1.0, 1.0, 1.0]

    # 顺序执行（模拟同步）
    print("\n  [顺序执行] 依次 await 三个任务：")
    t0 = time.perf_counter()
    for i, d in enumerate(durations):
        result = await task(f"任务{i+1}", d)
        print(f"    {result}")
    elapsed = time.perf_counter() - t0
    print(f"  顺序总耗时: {elapsed:.2f}s（约 {len(durations)} 秒）")

    # 并发执行（asyncio.gather）
    print("\n  [并发执行] 用 gather() 同时运行三个任务：")
    t0 = time.perf_counter()
    results = await asyncio.gather(
        task("任务1", durations[0]),
        task("任务2", durations[1]),
        task("任务3", durations[2]),
    )
    elapsed = time.perf_counter() - t0
    for r in results:
        print(f"    {r}")
    print(f"  并发总耗时: {elapsed:.2f}s（约 1 秒，节省 {len(durations)-1} 秒）")


# ============================================================
# Section 3: asyncio.gather()
# ============================================================

async def fake_api(api_id: int) -> dict:
    """模拟调用一个 API，随机延迟"""
    delay = random.uniform(0.2, 0.8)
    await asyncio.sleep(delay)
    return {"api": api_id, "data": f"result_{api_id}", "delay": round(delay, 3)}


async def section3():
    print("\n--- Section 3: asyncio.gather() 并发请求 ---")

    print("  同时向 5 个 API 发起请求 ...")
    t0 = time.perf_counter()

    # gather 接受多个协程，并发执行，按顺序返回结果
    results = await asyncio.gather(
        fake_api(1),
        fake_api(2),
        fake_api(3),
        fake_api(4),
        fake_api(5),
    )

    elapsed = time.perf_counter() - t0
    print(f"  全部完成，耗时: {elapsed:.2f}s（结果按原始顺序排列）")
    for r in results:
        print(f"    API {r['api']}: {r['data']}  (延迟 {r['delay']}s)")

    # gather 也可以传入列表（用 * 解包）
    print("\n  用列表 + 解包方式：")
    coros = [fake_api(i) for i in range(6, 9)]
    results2 = await asyncio.gather(*coros)
    print(f"  结果: {[r['data'] for r in results2]}")


# ============================================================
# Section 4: asyncio.create_task()
# ============================================================

async def background_job(name: str, delay: float) -> str:
    """后台任务"""
    await asyncio.sleep(delay)
    print(f"    [后台] {name} 完成")
    return name


async def section4():
    print("\n--- Section 4: asyncio.create_task() ---")

    print("  创建两个后台任务，主协程继续执行其他工作 ...")
    t0 = time.perf_counter()

    # create_task 立即将协程提交给事件循环，不等待
    task_a = asyncio.create_task(background_job("任务A", 0.5), name="task-A")
    task_b = asyncio.create_task(background_job("任务B", 0.3), name="task-B")

    print(f"  任务已创建: {task_a.get_name()}, {task_b.get_name()}")
    print("  主协程继续做其他事情 ...")
    await asyncio.sleep(0.1)   # 模拟主协程的其他工作
    print("  主协程其他工作完成，现在等待后台任务 ...")

    # 等待任务完成并获取结果
    result_b = await task_b
    result_a = await task_a
    print(f"  task_b 结果: {result_b}")
    print(f"  task_a 结果: {result_a}")
    print(f"  总耗时: {time.perf_counter() - t0:.2f}s")

    # 对比：用 asyncio.wait() 等待多个任务
    print("\n  用 asyncio.wait() 等待，可以区分完成/未完成：")
    t1 = asyncio.create_task(background_job("等待测试A", 0.4))
    t2 = asyncio.create_task(background_job("等待测试B", 0.2))
    done, pending = await asyncio.wait({t1, t2}, timeout=0.35)
    print(f"  已完成: {len(done)} 个，未完成: {len(pending)} 个")
    # 等待剩余任务
    for t in pending:
        await t


# ============================================================
# Section 5: 异步上下文管理器
# ============================================================

class AsyncDBConnection:
    """模拟异步数据库连接，实现 __aenter__ / __aexit__"""

    def __init__(self, db_url: str):
        self.db_url = db_url
        self.connected = False

    async def __aenter__(self):
        print(f"    [DB] 正在连接 {self.db_url} ...")
        await asyncio.sleep(0.05)   # 模拟异步连接耗时
        self.connected = True
        print(f"    [DB] 连接成功")
        return self                  # 返回 self 供 as 子句使用

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print(f"    [DB] 正在关闭连接 ...")
        await asyncio.sleep(0.02)   # 模拟异步关闭耗时
        self.connected = False
        print(f"    [DB] 连接已关闭")
        # 返回 False 表示不吞掉异常
        return False

    async def query(self, sql: str) -> list:
        if not self.connected:
            raise RuntimeError("未连接数据库")
        await asyncio.sleep(0.03)   # 模拟查询耗时
        return [{"id": 1, "sql": sql}]


async def section5():
    print("\n--- Section 5: 异步上下文管理器 async with ---")

    async with AsyncDBConnection("postgresql://localhost/mydb") as conn:
        print(f"    连接状态: {conn.connected}")
        rows = await conn.query("SELECT * FROM users LIMIT 1")
        print(f"    查询结果: {rows}")

    print(f"    退出 async with 后连接状态: {conn.connected}")

    # 演示异常时也会正确清理
    print("\n  异常情况下的资源清理：")
    try:
        async with AsyncDBConnection("postgresql://localhost/mydb") as conn:
            raise ValueError("模拟查询错误")
    except ValueError as e:
        print(f"    捕获异常: {e}（连接已被正确关闭）")


# ============================================================
# Section 6: 异步迭代器
# ============================================================

class AsyncCounter:
    """异步迭代器：从 start 数到 stop，每次迭代模拟异步延迟"""

    def __init__(self, start: int, stop: int, delay: float = 0.05):
        self.current = start
        self.stop = stop
        self.delay = delay

    def __aiter__(self):
        return self   # 返回自身作为迭代器

    async def __anext__(self) -> int:
        if self.current > self.stop:
            raise StopAsyncIteration
        await asyncio.sleep(self.delay)   # 模拟异步获取下一个值
        value = self.current
        self.current += 1
        return value


async def async_fibonacci(n: int):
    """异步生成器：生成前 n 个斐波那契数"""
    a, b = 0, 1
    for _ in range(n):
        await asyncio.sleep(0.02)   # 模拟异步计算/IO
        yield a
        a, b = b, a + b


async def section6():
    print("\n--- Section 6: 异步迭代器 async for ---")

    print("  AsyncCounter(1, 5) 迭代：")
    async for n in AsyncCounter(1, 5):
        print(f"    计数: {n}")

    print("\n  async_fibonacci(8) 异步生成器：")
    fibs = []
    async for num in async_fibonacci(8):
        fibs.append(num)
    print(f"    斐波那契数列: {fibs}")


# ============================================================
# Section 7: asyncio.Queue 生产者-消费者
# ============================================================

async def producer(queue: asyncio.Queue, producer_id: int, items: list):
    """生产者：将 items 放入队列"""
    for item in items:
        await asyncio.sleep(random.uniform(0.05, 0.15))  # 模拟生产耗时
        await queue.put(item)
        print(f"    [生产者{producer_id}] 放入: {item}  (队列大小: {queue.qsize()})")
    print(f"    [生产者{producer_id}] 生产完毕")


async def consumer(queue: asyncio.Queue, consumer_id: int, results: list):
    """消费者：持续从队列取出并处理，直到收到 None 哨兵"""
    while True:
        item = await queue.get()
        if item is None:            # None 作为停止信号
            queue.task_done()
            break
        await asyncio.sleep(0.1)    # 模拟处理耗时
        results.append(item)
        print(f"    [消费者{consumer_id}] 处理: {item}")
        queue.task_done()
    print(f"    [消费者{consumer_id}] 退出")


async def section7():
    print("\n--- Section 7: asyncio.Queue 生产者-消费者 ---")

    queue: asyncio.Queue = asyncio.Queue(maxsize=5)
    results = []

    # 2 个生产者，各生产 3 个任务
    producers = [
        asyncio.create_task(producer(queue, 1, ["A1", "A2", "A3"])),
        asyncio.create_task(producer(queue, 2, ["B1", "B2", "B3"])),
    ]

    # 2 个消费者
    consumers = [
        asyncio.create_task(consumer(queue, 1, results)),
        asyncio.create_task(consumer(queue, 2, results)),
    ]

    # 等待所有生产者完成
    await asyncio.gather(*producers)

    # 发送停止信号（每个消费者一个 None）
    for _ in consumers:
        await queue.put(None)

    # 等待所有消费者退出
    await asyncio.gather(*consumers)

    print(f"\n  所有任务处理完毕，结果: {sorted(results)}")


# ============================================================
# Section 8: run_in_executor — 在异步中运行同步代码
# ============================================================

def blocking_io(filename: str) -> str:
    """模拟阻塞 IO 操作（同步函数）"""
    time.sleep(0.2)   # 阻塞调用，不能直接 await
    return f"读取文件 {filename} 完成"


def cpu_bound(n: int) -> int:
    """模拟 CPU 密集型计算（同步函数）"""
    total = sum(i * i for i in range(n))
    return total


async def section8():
    print("\n--- Section 8: run_in_executor — 混合同步与异步 ---")

    loop = asyncio.get_event_loop()

    # 方式1：loop.run_in_executor(None, func, *args)
    # None 表示使用默认 ThreadPoolExecutor
    print("  [方式1] loop.run_in_executor() 运行阻塞 IO：")
    t0 = time.perf_counter()
    result = await loop.run_in_executor(None, blocking_io, "data.txt")
    print(f"    {result}  耗时: {time.perf_counter() - t0:.2f}s")

    # 方式2：asyncio.to_thread (Python 3.9+，更简洁)
    print("\n  [方式2] asyncio.to_thread() 运行阻塞 IO（Python 3.9+）：")
    t0 = time.perf_counter()
    result = await asyncio.to_thread(blocking_io, "config.json")
    print(f"    {result}  耗时: {time.perf_counter() - t0:.2f}s")

    # 并发运行多个阻塞任务
    print("\n  并发运行 3 个阻塞 IO 任务：")
    t0 = time.perf_counter()
    results = await asyncio.gather(
        asyncio.to_thread(blocking_io, "file1.txt"),
        asyncio.to_thread(blocking_io, "file2.txt"),
        asyncio.to_thread(blocking_io, "file3.txt"),
    )
    elapsed = time.perf_counter() - t0
    for r in results:
        print(f"    {r}")
    print(f"  并发耗时: {elapsed:.2f}s（3 个任务各需 0.2s，并发约 0.2s）")

    # CPU 密集型：使用 ProcessPoolExecutor 更合适，但演示 ThreadPoolExecutor
    print("\n  [CPU密集] 用自定义 executor 运行 CPU 计算：")
    with ThreadPoolExecutor(max_workers=2) as executor:
        t0 = time.perf_counter()
        result = await loop.run_in_executor(executor, cpu_bound, 1_000_000)
        print(f"    sum of squares(1M): {result}  耗时: {time.perf_counter() - t0:.2f}s")


# ============================================================
# Section 9: 综合小程序 — 异步爬虫模拟器
# ============================================================

async def fetch_url(
    session_id: int,
    url: str,
    semaphore: asyncio.Semaphore,
    results: list,
):
    """模拟抓取一个 URL，受 Semaphore 限制并发数"""
    async with semaphore:   # 限制同时最多 3 个并发
        delay = random.uniform(0.1, 1.0)
        t0 = time.perf_counter()
        await asyncio.sleep(delay)   # 模拟网络请求
        elapsed = time.perf_counter() - t0
        status = random.choice([200, 200, 200, 404, 500])
        result = {
            "url": url,
            "status": status,
            "time": round(elapsed, 3),
            "worker": session_id,
        }
        results.append(result)
        icon = "✓" if status == 200 else "✗"
        print(f"    {icon} [{status}] {url}  ({elapsed:.2f}s)  worker={session_id}")
        return result


async def section9():
    print("\n--- Section 9: 综合小程序 — 异步爬虫模拟器 ---")

    urls = [
        "https://example.com/page1",
        "https://example.com/page2",
        "https://api.example.com/users",
        "https://api.example.com/posts",
        "https://blog.example.com/article1",
        "https://blog.example.com/article2",
        "https://shop.example.com/products",
        "https://shop.example.com/cart",
        "https://news.example.com/latest",
        "https://news.example.com/trending",
    ]

    semaphore = asyncio.Semaphore(3)   # 最多 3 个并发请求
    results = []

    print(f"  共 {len(urls)} 个 URL，并发限制: 3")
    print("  开始抓取 ...\n")

    # 顺序抓取（对比基准）
    print("  [顺序抓取] 逐个请求：")
    t0 = time.perf_counter()
    for i, url in enumerate(urls):
        delay = random.uniform(0.1, 1.0)
        await asyncio.sleep(delay)
    seq_time = time.perf_counter() - t0
    print(f"  顺序耗时（估算）: {seq_time:.2f}s\n")

    # 并发抓取（带 Semaphore 限流）
    print("  [并发抓取] asyncio + Semaphore(3)：")
    t0 = time.perf_counter()
    tasks = [
        asyncio.create_task(fetch_url(i % 3 + 1, url, semaphore, results))
        for i, url in enumerate(urls)
    ]
    await asyncio.gather(*tasks)
    concurrent_time = time.perf_counter() - t0

    # 统计结果
    success = sum(1 for r in results if r["status"] == 200)
    failed = len(results) - success
    print(f"\n  并发耗时: {concurrent_time:.2f}s")
    print(f"  成功: {success}，失败: {failed}，共 {len(results)} 个")
    print(f"  加速比: {seq_time / concurrent_time:.1f}x")


# ============================================================
# 主入口
# ============================================================

async def main():
    print("=" * 60)
    print("  Week 10 Demo：异步编程 asyncio & async/await")
    print("=" * 60)

    await section1()
    await section2()
    await section3()
    await section4()
    await section5()
    await section6()
    await section7()
    await section8()
    await section9()

    print("\n" + "=" * 60)
    print("  所有 Demo 运行完毕！")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
