# Week2 — Conditionals & Loops & Functions

## 学习目标

- [ ] 使用 if/elif/else 控制程序流程
- [ ] 使用 for 和 while 循环处理重复任务
- [ ] 定义和调用函数，理解参数与返回值

---

## 核心概念

### 1. 条件语句 if/elif/else

```
        ┌─────────────┐
        │   条件判断   │
        └──────┬──────┘
               │
        ┌──────▼──────┐
        │  if 条件1?  │──True──→ 执行块1
        └──────┬──────┘
               │False
        ┌──────▼──────┐
        │ elif 条件2? │──True──→ 执行块2
        └──────┬──────┘
               │False
        ┌──────▼──────┐
        │    else     │────────→ 执行块3
        └─────────────┘
```

```python
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "D"

print(f"成绩等级: {grade}")   # B
```

官方文档：https://docs.python.org/zh-cn/3/tutorial/controlflow.html#if-statements

---

### 2. for 循环

```
        ┌──────────────────┐
        │  取序列下一个元素  │◄──────┐
        └────────┬─────────┘       │
                 │                 │
          ┌──────▼──────┐          │
          │  还有元素?   │──True────┘
          └──────┬──────┘
                 │False
          ┌──────▼──────┐
          │    结束      │
          └─────────────┘
```

```python
# 遍历列表
fruits = ["苹果", "香蕉", "橙子"]
for fruit in fruits:
    print(fruit)

# range() 生成数字序列
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):     # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2): # 0, 2, 4, 6, 8（步长2）
    print(i)
```

---

### 3. while 循环

```
        ┌──────────────┐
        │   检查条件    │◄──────┐
        └──────┬───────┘       │
               │               │
        ┌──────▼──────┐        │
        │   条件为真?  │──True──┤
        └──────┬──────┘        │
               │False          │
        ┌──────▼──────┐        │
        │    结束      │   执行循环体
        └─────────────┘
```

```python
count = 0
while count < 5:
    print(f"count = {count}")
    count += 1   # 别忘了更新条件，否则死循环！
```

#### break 和 continue

```python
# break：立即退出循环
for i in range(10):
    if i == 5:
        break       # 遇到5就停止
    print(i)        # 输出 0 1 2 3 4

# continue：跳过本次，继续下一次
for i in range(10):
    if i % 2 == 0:
        continue    # 跳过偶数
    print(i)        # 输出 1 3 5 7 9
```

官方文档：https://docs.python.org/zh-cn/3/tutorial/controlflow.html#for-statements

---

### 4. 函数 def

> **类比：函数 = 可复用的菜谱**
>
> 菜谱写好一次，随时可以按照它做菜。函数定义好一次，随时可以调用。
> 食材 = 参数，做好的菜 = 返回值。

```python
# 定义函数
def greet(name, greeting="你好"):   # greeting 有默认值
    """向某人打招呼（这是文档字符串）"""
    message = f"{greeting}，{name}！"
    return message

# 调用函数
result = greet("Alice")
print(result)                    # 你好，Alice！

result2 = greet("Bob", "早上好")
print(result2)                   # 早上好，Bob！
```

#### 函数要点

```
def 函数名(参数1, 参数2=默认值):
    """文档字符串（可选）"""
    # 函数体
    return 返回值    # 没有 return 则返回 None
```

- 参数可以有默认值（默认参数放在最后）
- `return` 可以返回任意类型，包括多个值
- 函数内的变量是局部变量，外部无法访问

官方文档：https://docs.python.org/zh-cn/3/tutorial/controlflow.html#defining-functions

---

## Demo 演示

运行方式：`python demo.py`

详见 [demo.py](./demo.py)（含猜数字小游戏）

---

## 本周小结

| 概念 | 关键点 |
|------|--------|
| if/elif/else | 条件分支，缩进表示代码块 |
| for | 遍历序列，`range()` 生成数字 |
| while | 条件为真时循环，注意更新条件 |
| break | 立即退出循环 |
| continue | 跳过本次循环 |
| def | 定义函数，`return` 返回值 |

---

## 完成标记

- [ ] 我已掌握：if/elif/else 的写法和缩进规则
- [ ] 我已掌握：for 循环和 range() 的用法
- [ ] 我已掌握：while 循环及 break/continue
- [ ] 我已掌握：定义函数、传参、返回值
- [ ] 我已运行：demo.py 并完成猜数字游戏
