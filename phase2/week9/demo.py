# ============================================================
# Week 9 Demo：多线程 & 多进程
# 运行方式：python demo.py
# ============================================================

import threading
import multiprocessing
import concurrent.futures
import queue
import time
import random

# ============================================================
# Section 1: 基础线程创建
# ============================================================
print("\n--- Section 1: 基础线程创建 ---")

def worker(name, duration):
    """模拟一个耗时任务"""
    print(f"  [{name}] 开始工作，预计耗时 {duration}s")
    time.sleep(duration)
    print(f"  [{name}] 工作完成")

# 创建3个线程
threads = []
for i in range(1, 4):
    t = threading.Thread(target=worker, args=(f"线程-{i}", i * 0.3), name=f"Worker-{i}")
    threads.append(t)

start = time.perf_counter()
for t in threads:
    t.start()
    print(f"  {t.name} 已启动，is_alive={t.is_alive()}")

for t in threads:
    t.join()  # 等待所有线程完成

elapsed = time.perf_counter() - start
print(f"  3个线程并发完成，总耗时: {elapsed:.2f}s（顺序执行需要 {0.3+0.6+0.9:.1f}s）")

# ============================================================
# Section 2: 继承 Thread 类
# ============================================================
print("\n--- Section 2: 继承 Thread 类 ---")

class WorkerThread(threading.Thread):
    """自定义线程类，通过继承 threading.Thread 实现"""

    def __init__(self, task_id, data):
        super().__init__(name=f"WorkerThread-{task_id}")
        self.task_id = task_id
        self.data = data
        self.result = None  # 用于存储计算结果

    def run(self):
        """重写 run 方法，定义线程执行逻辑"""
        print(f"  [{self.name}] 处理数据: {self.data}")
        time.sleep(0.2)
        self.result = sum(self.data)  # 计算列表之和
        print(f"  [{self.name}] 结果: {self.result}")

# 创建并启动自定义线程
worker_threads = [
    WorkerThread(1, [1, 2, 3, 4, 5]),
    WorkerThread(2, [10, 20, 30]),
    WorkerThread(3, [100, 200]),
]

for t in worker_threads:
    t.start()
for t in worker_threads:
    t.join()

for t in worker_threads:
    print(f"  {t.name} 最终结果: {t.result}")

# ============================================================
# Section 3: GIL 演示 - IO密集型 vs CPU密集型
# ============================================================
print("\n--- Section 3: GIL 演示 ---")

# --- IO密集型：多线程有效 ---
print("  [IO密集型] 模拟下载5个URL")

def simulate_download(url_id):
    """模拟网络下载（IO等待期间释放GIL）"""
    time.sleep(0.5)  # 模拟网络延迟
    return f"url-{url_id} 下载完成"

# 顺序执行
start = time.perf_counter()
for i in range(5):
    simulate_download(i)
seq_time = time.perf_counter() - start
print(f"  顺序下载耗时: {seq_time:.2f}s")

# 多线程执行
start = time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
    results = list(executor.map(simulate_download, range(5)))
thread_time = time.perf_counter() - start
print(f"  多线程下载耗时: {thread_time:.2f}s  （加速比: {seq_time/thread_time:.1f}x）")

# --- CPU密集型：多线程受GIL限制 ---
print("\n  [CPU密集型] 计算平方和（受GIL限制）")

def cpu_task(n):
    """CPU密集型任务：计算平方和"""
    return sum(i * i for i in range(n))

N = 500_000

# 顺序执行
start = time.perf_counter()
for _ in range(4):
    cpu_task(N)
seq_time = time.perf_counter() - start
print(f"  顺序执行耗时: {seq_time:.3f}s")

# 多线程执行（由于GIL，不会更快）
start = time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
    list(executor.map(cpu_task, [N] * 4))
thread_time = time.perf_counter() - start
print(f"  多线程执行耗时: {thread_time:.3f}s  （GIL导致无法真正并行）")
print("  提示：CPU密集型任务应使用 ProcessPoolExecutor")

# ============================================================
# Section 4: Lock 防止竞态条件
# ============================================================
print("\n--- Section 4: Lock 防止竞态条件 ---")

# 无锁版本（存在竞态条件）
counter_no_lock = 0

def increment_no_lock():
    global counter_no_lock
    for _ in range(10000):
        counter_no_lock += 1  # 非原子操作，可能出现竞态

threads = [threading.Thread(target=increment_no_lock) for _ in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"  无锁计数器结果: {counter_no_lock}（期望: 50000，可能不一致）")

# 有锁版本（正确）
counter_with_lock = 0
lock = threading.Lock()

def increment_with_lock():
    global counter_with_lock
    for _ in range(10000):
        with lock:  # 使用 with 语句自动获取/释放锁
            counter_with_lock += 1

threads = [threading.Thread(target=increment_with_lock) for _ in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"  有锁计数器结果: {counter_with_lock}（期望: 50000，始终正确）")

# ============================================================
# Section 5: Event 线程通信
# ============================================================
print("\n--- Section 5: Event 线程通信 ---")

data_ready = threading.Event()  # 创建事件对象
shared_data = []

def producer():
    """生产者：准备数据后发出信号"""
    print("  [生产者] 开始准备数据...")
    time.sleep(0.5)
    shared_data.extend([1, 2, 3, 4, 5])
    print("  [生产者] 数据准备完毕，发出信号")
    data_ready.set()  # 设置事件，通知消费者

def consumer():
    """消费者：等待信号后处理数据"""
    print("  [消费者] 等待数据...")
    data_ready.wait()  # 阻塞直到事件被设置
    print(f"  [消费者] 收到信号，处理数据: {shared_data}")

p = threading.Thread(target=producer)
c = threading.Thread(target=consumer)
c.start()
p.start()
p.join()
c.join()

# ============================================================
# Section 6: Queue 生产者-消费者
# ============================================================
print("\n--- Section 6: Queue 生产者-消费者 ---")

task_queue = queue.Queue(maxsize=10)  # 线程安全队列

def producer_fn(producer_id, num_items):
    """生产者：向队列放入任务"""
    for i in range(num_items):
        item = f"P{producer_id}-任务{i}"
        task_queue.put(item)  # 队列满时自动阻塞
        print(f"  [生产者{producer_id}] 放入: {item}")
        time.sleep(0.05)

def consumer_fn(consumer_id):
    """消费者：从队列取出并处理任务"""
    while True:
        try:
            item = task_queue.get(timeout=1)  # 超时退出
            print(f"  [消费者{consumer_id}] 处理: {item}")
            time.sleep(0.1)
            task_queue.task_done()  # 标记任务完成
        except queue.Empty:
            break  # 队列空且超时，退出

# 启动2个生产者和2个消费者
producers = [threading.Thread(target=producer_fn, args=(i, 3)) for i in range(1, 3)]
consumers = [threading.Thread(target=consumer_fn, args=(i,)) for i in range(1, 3)]

for t in producers + consumers:
    t.start()
for t in producers:
    t.join()
task_queue.join()  # 等待所有任务被处理
for t in consumers:
    t.join()

print("  所有任务处理完毕")

# ============================================================
# Section 7: ThreadPoolExecutor
# ============================================================
print("\n--- Section 7: ThreadPoolExecutor ---")

def fetch_data(item_id):
    """模拟IO任务"""
    time.sleep(random.uniform(0.1, 0.4))
    return f"数据-{item_id}"

# submit() 提交单个任务
print("  [submit] 提交单个任务:")
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
    futures = [executor.submit(fetch_data, i) for i in range(5)]
    for f in futures:
        print(f"    结果: {f.result()}")

# map() 批量提交
print("  [map] 批量提交:")
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
    results = list(executor.map(fetch_data, range(5)))
    print(f"    结果: {results}")

# as_completed() 按完成顺序获取
print("  [as_completed] 按完成顺序获取:")
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
    future_map = {executor.submit(fetch_data, i): i for i in range(5)}
    for future in concurrent.futures.as_completed(future_map):
        item_id = future_map[future]
        print(f"    任务 {item_id} 完成: {future.result()}")

# ============================================================
# Section 8: ProcessPoolExecutor
# ============================================================
print("\n--- Section 8: ProcessPoolExecutor ---")

def is_prime(n):
    """判断是否为质数（CPU密集型）"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

numbers = list(range(10000, 10100))

# 顺序执行
start = time.perf_counter()
seq_results = [is_prime(n) for n in numbers]
seq_time = time.perf_counter() - start
print(f"  顺序执行耗时: {seq_time:.4f}s")

# 多进程执行（必须在 __name__ == '__main__' 保护下运行，防止子进程递归启动）
if __name__ == "__main__":
    start = time.perf_counter()
    with concurrent.futures.ProcessPoolExecutor() as executor:
        proc_results = list(executor.map(is_prime, numbers))
    proc_time = time.perf_counter() - start
    print(f"  多进程执行耗时: {proc_time:.4f}s")
    assert seq_results == proc_results, "结果不一致！"
    primes = [n for n, p in zip(numbers, seq_results) if p]
    print(f"  找到质数: {primes[:5]}... 共{len(primes)}个，结果一致 ✓")
else:
    primes = [n for n, p in zip(numbers, seq_results) if p]
    print(f"  (多进程跳过，需在 __main__ 下运行) 顺序找到质数: {primes[:5]}... 共{len(primes)}个")

# ============================================================
# Section 9: 综合小程序 - 并发文件下载模拟器
# ============================================================
print("\n--- Section 9: 综合小程序 - 并发文件下载模拟器 ---")

# 模拟10个文件，大小不同（用sleep时间表示下载耗时）
files = [
    {"name": f"file_{i:02d}.zip", "size_mb": random.randint(10, 100)}
    for i in range(1, 11)
]

def download_file(file_info):
    """模拟文件下载，文件越大耗时越长"""
    name = file_info["name"]
    size = file_info["size_mb"]
    duration = size / 200  # 模拟下载速度：200MB/s
    time.sleep(duration)
    return name, size, duration

# 顺序下载
print("  [顺序下载]")
start = time.perf_counter()
for f in files:
    name, size, dur = download_file(f)
    print(f"    下载完成: {name} ({size}MB, {dur:.2f}s)")
seq_total = time.perf_counter() - start
print(f"  顺序下载总耗时: {seq_total:.2f}s")

# 并发下载（3个线程）
print("\n  [并发下载] max_workers=3")
start = time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
    future_to_file = {executor.submit(download_file, f): f for f in files}
    for future in concurrent.futures.as_completed(future_to_file):
        name, size, dur = future.result()
        elapsed = time.perf_counter() - start
        print(f"    [{elapsed:.2f}s] 下载完成: {name} ({size}MB)")
concurrent_total = time.perf_counter() - start

print(f"\n  并发下载总耗时: {concurrent_total:.2f}s")
print(f"  顺序下载总耗时: {seq_total:.2f}s")
print(f"  节省时间: {seq_total - concurrent_total:.2f}s  （加速比: {seq_total/concurrent_total:.1f}x）")

print("\n============================================================")
print("Week 9 Demo 运行完毕！")
print("============================================================")
