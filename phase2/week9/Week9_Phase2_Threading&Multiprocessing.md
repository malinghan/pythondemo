# Week9 — Threading & Multiprocessing

## 学习目标

- [ ] 理解进程与线程的区别
- [ ] 掌握 threading 模块创建和管理线程
- [ ] 理解 GIL（全局解释器锁）的影响
- [ ] 掌握线程同步：Lock、Event、Queue
- [ ] 掌握 multiprocessing 模块创建进程
- [ ] 理解多进程 vs 多线程的适用场景
- [ ] 掌握进程池 ProcessPoolExecutor 和线程池 ThreadPoolExecutor

---

## 核心概念

### 1. 进程 vs 线程

```
进程A                    进程B
┌─────────────────┐     ┌─────────────────┐
│  内存空间(独立)  │     │  内存空间(独立)  │
│  ┌───┐ ┌───┐   │     │  ┌───┐          │
│  │线程│ │线程│   │     │  │线程│          │
│  │ 1 │ │ 2 │   │     │  │ 1 │          │
│  └───┘ └───┘   │     │  └───┘          │
└─────────────────┘     └─────────────────┘
```

- **进程**：操作系统分配资源的基本单位，拥有独立的内存空间
- **线程**：进程内的执行单元，同一进程的线程共享内存空间
- **类比**：进程 = 餐厅，线程 = 服务员；多个服务员共享同一个厨房（内存）

---

### 2. threading 模块

创建线程的两种方式：

```python
# 方式1：传入函数
t = threading.Thread(target=fn, args=(...))

# 方式2：继承 Thread 类
class MyThread(threading.Thread):
    def run(self):
        ...
```

常用方法：
- `start()` — 启动线程
- `join()` — 等待线程结束
- `is_alive()` — 检查线程是否还在运行
- `daemon = True` — 设为守护线程（主线程退出时自动结束）

官方文档：https://docs.python.org/zh-cn/3/library/threading.html

---

### 3. GIL（全局解释器锁）

```
线程1 ──→ 获取GIL ──→ 执行Python字节码 ──→ 释放GIL
线程2 ──→ 等待GIL ──────────────────────→ 获取GIL ──→ ...
```

- **类比**：GIL = 只有一把钥匙的厕所，同一时刻只有一个线程能用
- **CPU密集型**：多线程无法真正并行（受GIL限制），应使用多进程
- **IO密集型**：多线程有效（等待IO时释放GIL，其他线程可以运行）

---

### 4. 线程同步

**Lock（互斥锁）**：防止竞态条件，确保同一时刻只有一个线程访问共享资源

**Event（事件）**：线程间信号通知，一个线程等待另一个线程发出信号

**Queue（队列）**：线程安全的队列，适合生产者-消费者模式

```
生产者线程 ──→ [Queue] ──→ 消费者线程
```

---

### 5. multiprocessing 模块

```python
from multiprocessing import Process, Queue, Pipe, Value, Array

p = Process(target=fn, args=(...))
p.start()
p.join()
```

- **Queue / Pipe**：进程间通信
- **Value / Array**：共享内存

官方文档：https://docs.python.org/zh-cn/3/library/multiprocessing.html

---

### 6. concurrent.futures（推荐方式）

```python
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed

with ThreadPoolExecutor(max_workers=4) as executor:
    future = executor.submit(fn, arg)
    results = executor.map(fn, iterable)
```

- **类比**：线程池/进程池 = 外包公司，按需分配工人，不用自己管理
- `submit()` — 提交单个任务，返回 Future 对象
- `map()` — 批量提交任务
- `as_completed()` — 按完成顺序获取结果

官方文档：https://docs.python.org/zh-cn/3/library/concurrent.futures.html

---

### 7. 适用场景对比表

| 场景 | 推荐方案 | 原因 |
|------|----------|------|
| IO密集型（网络/文件） | 多线程 / asyncio | GIL在IO等待时释放 |
| CPU密集型（计算） | 多进程 | 绕过GIL，真正并行 |
| 简单并发 | concurrent.futures | 高层API，易用 |

---

## Demo演示

运行 `demo.py` 查看以下演示：

1. 基础线程创建
2. 继承 Thread 类
3. GIL 演示 — IO密集型 vs CPU密集型
4. Lock 防止竞态条件
5. Event 线程通信
6. Queue 生产者-消费者
7. ThreadPoolExecutor
8. ProcessPoolExecutor
9. 综合小程序 — 并发文件下载模拟器

---

## 本周小结

| 知识点 | 关键类/函数 | 适用场景 |
|--------|------------|---------|
| 基础线程 | `threading.Thread` | 简单并发任务 |
| 线程同步 | `Lock`, `Event`, `Queue` | 共享资源保护 |
| 多进程 | `multiprocessing.Process` | CPU密集型任务 |
| 线程池 | `ThreadPoolExecutor` | IO密集型批量任务 |
| 进程池 | `ProcessPoolExecutor` | CPU密集型批量任务 |

---

## 完成标记

- [ ] 阅读核心概念
- [ ] 运行 demo.py 并理解每个示例
- [ ] 在 Jupyter Notebook 中完成练习
- [ ] 能独立解释 GIL 的影响
- [ ] 能根据场景选择合适的并发方案
