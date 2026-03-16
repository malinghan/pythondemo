# Week10 — Asyncio & Async/Await

## 学习目标

- [ ] 理解异步编程的概念和事件循环
- [ ] 掌握 async def 和 await 关键字
- [ ] 理解协程（coroutine）与线程的区别
- [ ] 掌握 asyncio.gather() 并发执行多个协程
- [ ] 掌握 asyncio.create_task() 创建任务
- [ ] 理解异步上下文管理器和异步迭代器
- [ ] 掌握 asyncio.Queue 异步队列
- [ ] 了解 aiofiles / aiohttp 等异步库的使用模式

---

## 核心概念

### 1. 同步 vs 异步 vs 多线程

```
同步（顺序执行）:
任务A ████████░░░░░░░░░░░░░░░░
任务B         ████████░░░░░░░░
任务C                 ████████
时间 ──────────────────────────→

多线程（并发，受GIL限制）:
线程1 ████░░██░░████░░░░░░░░░░
线程2 ░░████░░██░░░░████░░░░░░
时间 ──────────────────────────→

异步（单线程，事件循环）:
协程A ██░░░░██░░░░██░░░░░░░░░░  (等待IO时让出控制权)
协程B ░░██░░░░██░░░░██░░░░░░░░
时间 ──────────────────────────→
```

**类比：** 异步 = 一个人同时煮饭+烧水+炒菜，等待的时候去做别的事，而不是傻等。

---

### 2. 事件循环（Event Loop）

```
          ┌─────────────────────────┐
          │       事件循环           │
          │  ┌─────────────────┐   │
          │  │  就绪队列        │   │
          │  │  [协程A, 协程C] │   │
          │  └────────┬────────┘   │
          │           │ 取出执行    │
          │  ┌────────▼────────┐   │
          │  │  执行协程        │   │
          │  │  遇到await暂停  │   │
          │  └────────┬────────┘   │
          │           │ IO完成回调  │
          │  ┌────────▼────────┐   │
          │  │  等待队列        │   │
          │  │  [协程B(等待IO)]│   │
          │  └─────────────────┘   │
          └─────────────────────────┘
```

事件循环是 asyncio 的核心，它不断地从就绪队列中取出协程执行，遇到 `await` 时暂停当前协程并切换到其他就绪协程，IO 完成后再将协程放回就绪队列。

---

### 3. async def / await / coroutine

- `async def` 定义协程函数，调用后返回协程对象（不会立即执行）
- `await` 暂停当前协程，等待另一个协程/Future 完成，同时让出控制权给事件循环
- 协程对象不会自动执行，需要被事件循环调度
- `asyncio.run()` 是程序入口点，创建事件循环并运行顶层协程

```python
async def my_coroutine():
    await asyncio.sleep(1)  # 暂停1秒，让出控制权
    return "done"

# 调用只返回协程对象，不执行
coro = my_coroutine()

# 需要用 asyncio.run() 或 await 来执行
asyncio.run(my_coroutine())
```

---

### 4. asyncio.gather() vs asyncio.create_task()

```
gather() — 等待所有协程完成：
主协程 ──► gather([A, B, C]) ──► 等待全部完成 ──► 返回结果列表

create_task() — 立即调度，不阻塞：
主协程 ──► create_task(A) ──► 继续执行其他代码
         ──► create_task(B) ──► 继续执行其他代码
         ──► await task_A  ──► 等待结果
```

- `gather()`：并发等待所有协程完成，收集结果列表，适合"全部完成才继续"
- `create_task()`：立即调度任务到事件循环，不等待，可以先做其他事，适合"后台任务"

---

### 5. 异步上下文管理器 async with

- 实现 `__aenter__` 和 `__aexit__` 方法（均为协程）
- 常见用途：异步文件操作（aiofiles）、异步 HTTP 请求（aiohttp）、异步数据库连接

```python
class AsyncResource:
    async def __aenter__(self):
        await asyncio.sleep(0)  # 模拟异步初始化
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await asyncio.sleep(0)  # 模拟异步清理

async def main():
    async with AsyncResource() as res:
        pass  # 使用资源
```

---

### 6. 异步迭代器 async for

- 实现 `__aiter__` 和 `__anext__` 方法
- `__anext__` 是协程，可以在每次迭代时执行异步操作
- 用于异步生成数据流，如逐行读取异步文件、流式 API 响应

```python
class AsyncStream:
    def __aiter__(self):
        return self

    async def __anext__(self):
        data = await fetch_next_chunk()  # 异步获取下一块数据
        if not data:
            raise StopAsyncIteration
        return data

async def main():
    async for chunk in AsyncStream():
        process(chunk)
```

---

### 7. asyncio.Queue 异步队列

生产者-消费者模式的异步版本：

```
生产者1 ──┐
生产者2 ──┼──► asyncio.Queue ──► 消费者1
生产者3 ──┘         │           消费者2
                    │
              put() / get()
              task_done() / join()
```

- `put(item)`：将元素放入队列（队列满时等待）
- `get()`：从队列取出元素（队列空时等待）
- `task_done()`：标记任务完成
- `join()`：等待队列中所有任务完成

---

### 8. 异步 vs 多线程 vs 多进程 选择指南

| 场景 | 推荐 | 原因 |
|------|------|------|
| 大量IO（网络/文件） | asyncio | 单线程，开销最小 |
| IO密集，用了同步库 | 多线程 | 无法改造为异步时 |
| CPU密集型计算 | 多进程 | 绕过GIL |
| 混合场景 | asyncio + run_in_executor | 在异步中运行同步代码 |

**官方文档：**
- [asyncio — 异步 I/O](https://docs.python.org/zh-cn/3/library/asyncio.html)
- [协程与任务](https://docs.python.org/zh-cn/3/library/asyncio-task.html)
- [await 表达式](https://docs.python.org/zh-cn/3/reference/expressions.html#await)

---

## Demo演示

运行 `demo.py` 查看所有示例的实际输出：

```bash
python demo.py
```

涵盖内容：
1. 第一个协程 — async def / await 基础
2. 同步 vs 异步对比 — 时间差异直观展示
3. asyncio.gather() — 并发收集结果
4. asyncio.create_task() — 后台任务
5. 异步上下文管理器 — async with
6. 异步迭代器 — async for
7. asyncio.Queue — 生产者消费者
8. run_in_executor — 混合同步代码
9. 综合小程序 — 异步爬虫模拟器

---

## 本周小结

| 知识点 | 关键 API | 适用场景 |
|--------|----------|----------|
| 协程基础 | `async def`, `await`, `asyncio.run()` | 所有异步程序入口 |
| 并发执行 | `asyncio.gather()` | 等待多个协程全部完成 |
| 后台任务 | `asyncio.create_task()` | 不阻塞主流程的任务 |
| 资源管理 | `async with` | 异步文件/网络/数据库 |
| 数据流 | `async for` | 异步迭代器/生成器 |
| 生产消费 | `asyncio.Queue` | 解耦生产者与消费者 |
| 混合模式 | `run_in_executor` / `asyncio.to_thread` | 在异步中调用同步代码 |
| 并发控制 | `asyncio.Semaphore` | 限制并发数量 |

**核心思想：** asyncio 不是让代码跑得更快，而是让等待时间不被浪费。适合 IO 密集型场景，CPU 密集型仍需多进程。

---

## 完成标记

- [ ] 阅读完核心概念部分
- [ ] 运行 demo.py 并理解每个 section 的输出
- [ ] 在 Jupyter Notebook 中逐个运行代码单元
- [ ] 能独立写出 asyncio.gather() 并发请求示例
- [ ] 能独立实现异步生产者-消费者模式
- [ ] 理解何时选择 asyncio vs 多线程 vs 多进程
