# Python 学习指南

## 一、学习计划

### 第一阶段：基础入门（2-4 周）

**目标：** 掌握 Python 基本语法，能写简单脚本

| 周次 | 内容 | 目标 |
|------|------|------|
| 第 1 周 | 环境搭建、变量、数据类型、运算符 | 能运行第一个 Python 程序 |
| 第 2 周 | 条件语句、循环、函数基础 | 能写简单的逻辑控制程序 |
| 第 3 周 | 列表、元组、字典、集合 | 熟练使用内置数据结构 |
| 第 4 周 | 字符串操作、文件读写、异常处理 | 能处理文件和错误 |

### 第二阶段：进阶提升（4-6 周）

**目标：** 掌握面向对象编程，理解模块化开发

| 周次 | 内容 | 目标 |
|------|------|------|
| 第 5-6 周 | 类与对象、继承、封装、多态 | 能用 OOP 思想设计程序 |
| 第 7 周 | 模块与包、标准库常用模块 | 能复用和组织代码 |
| 第 8 周 | 迭代器、生成器、装饰器 | 理解 Python 高级特性 |
| 第 9-10 周 | 并发编程（多线程/多进程/异步） | 能写并发程序 |

### 第三阶段：Web 开发方向（3 周）

**目标：** 掌握主流 Python Web 框架，能独立开发含 API、数据库、缓存的后端服务

---

#### Week 1：Flask

**核心概念**
- 路由与视图函数：`@app.route`、HTTP 方法（GET/POST/PUT/DELETE）
- 请求与响应：`request` 对象、`jsonify`、状态码
- 蓝图（Blueprint）：模块化拆分路由
- 中间件与钩子：`before_request`、`after_request`

**API 接口**
- 用 Flask 构建 RESTful API
- 请求参数解析：`request.args`、`request.json`、`request.form`
- 统一响应格式封装
- 错误处理：`@app.errorhandler`

**数据库访问**
- Flask-SQLAlchemy：ORM 模型定义、增删改查
- 数据库迁移：Flask-Migrate（基于 Alembic）
- 原生 SQL：`db.session.execute`
- 支持 SQLite（开发）/ MySQL / PostgreSQL（生产）

**缓存**
- Flask-Caching：配置 SimpleCache / Redis 后端
- 视图缓存：`@cache.cached(timeout=60)`
- 手动缓存：`cache.get` / `cache.set` / `cache.delete`

**实战项目**：用 Flask 实现一个用户管理 REST API（注册、登录、查询、删除），接入 SQLite + 内存缓存

---

#### Week 2：Django

**核心概念**
- MTV 架构：Model / Template / View
- 项目结构：`settings.py`、`urls.py`、`wsgi.py`
- Django Admin：自动生成后台管理界面
- 中间件（Middleware）机制

**API 接口**
- Django REST Framework（DRF）：Serializer、ViewSet、Router
- 认证与权限：`TokenAuthentication`、`IsAuthenticated`
- 分页：`PageNumberPagination`
- 过滤与搜索：`django-filter`

**数据库访问**
- Django ORM：模型定义、QuerySet API
- 数据库迁移：`makemigrations` / `migrate`
- 关联关系：`ForeignKey`、`ManyToManyField`、`OneToOneField`
- 原生 SQL：`raw()` / `connection.cursor()`

**缓存**
- Django Cache Framework：配置 LocMemCache / Redis
- 视图缓存：`@cache_page(60 * 15)`
- 模板片段缓存：`{% cache %}` 标签
- 低级缓存 API：`cache.get` / `cache.set`

**实战项目**：用 Django + DRF 实现一个博客 API（文章 CRUD、标签、评论），接入 PostgreSQL + Redis 缓存

---

#### Week 3：FastAPI

**核心概念**
- 路由与依赖注入：`APIRouter`、`Depends`
- Pydantic 数据模型：请求体校验、响应模型
- 自动文档：Swagger UI（`/docs`）、ReDoc（`/redoc`）
- 异步支持：`async def` 路由、`await`

**API 接口**
- 路径参数、查询参数、请求体的类型声明
- 响应模型：`response_model`、状态码
- 中间件：`@app.middleware("http")`
- 后台任务：`BackgroundTasks`

**数据库访问**
- SQLAlchemy（异步）：`AsyncSession`、`async with`
- ORM 模型定义与迁移（Alembic）
- 依赖注入数据库会话：`get_db` 依赖
- 也可选用 Tortoise-ORM（原生异步 ORM）

**缓存**
- `fastapi-cache2`：装饰器缓存 `@cache(expire=60)`
- Redis 后端：`aioredis` 异步客户端
- 手动缓存：在依赖或服务层封装 `get/set/delete`

**实战项目**：用 FastAPI 实现一个异步 TODO API（CRUD + 用户认证 JWT），接入 PostgreSQL（异步）+ Redis 缓存，自动生成 Swagger 文档

---

### 第四阶段：数据分析方向（3 个阶段）

**目标：** 掌握 Python 数据分析核心工具链，能完成从数据获取到可视化的完整分析流程

---

#### 阶段 1：NumPy

**核心内容**
- ndarray 创建：`np.array`、`np.zeros`、`np.ones`、`np.arange`、`np.linspace`
- 数组操作：索引、切片、reshape、transpose、flatten
- 广播机制（Broadcasting）
- 数学运算：向量化计算、矩阵乘法（`np.dot`、`@`）
- 统计函数：`mean`、`std`、`sum`、`min`、`max`、`percentile`
- 随机模块：`np.random`（正态分布、均匀分布、随机种子）
- 文件 IO：`np.save` / `np.load` / `np.loadtxt`

**实战**：用 NumPy 实现线性回归的矩阵解法，对比手写循环与向量化的性能差异

---

#### 阶段 2：Pandas

**核心内容**
- 数据结构：`Series`、`DataFrame` 的创建与属性
- 数据读写：`read_csv`、`read_excel`、`read_json`、`to_csv`
- 数据查看：`head`、`info`、`describe`、`shape`
- 索引操作：`loc`、`iloc`、布尔索引、`set_index`
- 数据清洗：缺失值（`dropna`、`fillna`）、重复值（`drop_duplicates`）、类型转换
- 数据变换：`apply`、`map`、`assign`、`rename`
- 分组聚合：`groupby`、`agg`、`pivot_table`
- 合并连接：`merge`、`concat`、`join`
- 时间序列：`DatetimeIndex`、`resample`、`rolling`

**实战**：用 Pandas 分析一份电商订单数据集（销售额统计、用户行为分析、月度趋势）

---

#### 阶段 3：Matplotlib 及可视化工具

**Matplotlib（基础）**
- 基本图表：折线图、柱状图、散点图、饼图、直方图
- 图表定制：标题、坐标轴标签、图例、颜色、样式
- 子图布局：`subplot`、`subplots`、`GridSpec`
- 保存图片：`savefig`

**Seaborn（统计可视化）**
- 分布图：`histplot`、`kdeplot`、`boxplot`、`violinplot`
- 关系图：`scatterplot`、`lineplot`、`heatmap`
- 分类图：`barplot`、`countplot`、`stripplot`
- 主题与调色板

**Plotly（交互式可视化）**
- `plotly.express`：快速绘制交互图表
- 交互功能：悬停提示、缩放、筛选
- 导出为 HTML

**实战**：结合 Pandas 分析结果，用 Matplotlib + Seaborn 生成完整的数据分析报告图表

---

#### 数据分析扩展清单

以下内容可在掌握核心工具后按需深入：

| 方向 | 工具 / 库 | 说明 |
|------|-----------|------|
| 数据获取 | `requests` + `BeautifulSoup` / `Scrapy` | 网络爬虫，抓取公开数据 |
| 数据获取 | `SQLAlchemy` + `psycopg2` | 从数据库读取数据 |
| 数据获取 | `openpyxl` / `xlrd` | 读写 Excel 文件 |
| 数据处理 | `Polars` | 高性能 DataFrame，Pandas 替代方案 |
| 数据处理 | `Dask` | 大数据集并行计算，超出内存时使用 |
| 统计分析 | `SciPy` | 假设检验、概率分布、优化算法 |
| 统计分析 | `Statsmodels` | 回归分析、时间序列统计模型 |
| 交互式分析 | `Jupyter Notebook` / `JupyterLab` | 数据分析标准工作环境 |
| 交互式分析 | `Streamlit` | 快速构建数据分析 Web 应用 |
| 交互式可视化 | `Bokeh` | 面向 Web 的交互式图表 |
| 交互式可视化 | `Altair` | 声明式可视化，基于 Vega-Lite |
| 地理数据 | `GeoPandas` / `Folium` | 地理空间数据分析与地图可视化 |
| 报告生成 | `nbconvert` / `Quarto` | 将 Notebook 导出为 PDF / HTML 报告 |

---

### 第五阶段：高阶方向（占位，暂不展开）

**目标：** 在完成前四个阶段后，按需选择深入的高阶方向

#### 机器学习

- Scikit-learn：分类、回归、聚类、模型评估
- TensorFlow / Keras：深度学习、神经网络
- PyTorch：研究向深度学习框架
- XGBoost / LightGBM：梯度提升树，竞赛常用

#### 自动化

- Selenium / Playwright：浏览器自动化、UI 测试
- Requests + BeautifulSoup：HTTP 自动化、数据抓取
- Airflow / Prefect：任务调度与数据管道
- Fabric / Paramiko：服务器自动化运维

> 此阶段内容待前序阶段完成后再细化展开。

---

## 二、基本概念清单

### 语法基础

- **变量与赋值**：动态类型，无需声明类型
- **数据类型**：`int`、`float`、`str`、`bool`、`None`、`bytes`
- **运算符**：算术、比较、逻辑、位运算、赋值运算符
- **注释**：单行 `#`，多行 `"""..."""`

### 控制流

- **条件语句**：`if / elif / else`
- **循环**：`for` 循环、`while` 循环
- **循环控制**：`break`、`continue`、`pass`
- **推导式**：列表推导式、字典推导式、集合推导式、生成器表达式

### 数据结构

| 类型 | 特点 | 示例 |
|------|------|------|
| `list` | 有序、可变、允许重复 | `[1, 2, 3]` |
| `tuple` | 有序、不可变 | `(1, 2, 3)` |
| `dict` | 键值对、无序（3.7+ 有序） | `{"a": 1}` |
| `set` | 无序、不重复 | `{1, 2, 3}` |

### 函数

- **定义**：`def`、`lambda` 匿名函数
- **参数类型**：位置参数、关键字参数、默认参数、`*args`、`**kwargs`
- **作用域**：`local`、`enclosing`、`global`、`built-in`（LEGB 规则）
- **高阶函数**：`map()`、`filter()`、`reduce()`

### 面向对象

- **类与实例**：`class` 关键字，`__init__` 构造方法
- **继承**：单继承、多继承、`super()`
- **魔术方法**：`__str__`、`__repr__`、`__len__`、`__eq__` 等
- **属性装饰器**：`@property`、`@staticmethod`、`@classmethod`

### 模块与包

- **导入**：`import`、`from ... import`、`as` 别名
- **标准库常用模块**：`os`、`sys`、`re`、`json`、`datetime`、`collections`、`itertools`
- **包管理**：`pip`、`venv`、`conda`

### 高级特性

- **迭代器**：`__iter__`、`__next__`，`iter()` 和 `next()`
- **生成器**：`yield` 关键字，惰性求值
- **装饰器**：函数装饰器、类装饰器，`functools.wraps`
- **上下文管理器**：`with` 语句，`__enter__` / `__exit__`
- **类型注解**：`typing` 模块，`int`、`str`、`List`、`Dict`、`Optional`

### 异常处理

- **捕获异常**：`try / except / else / finally`
- **抛出异常**：`raise`
- **自定义异常**：继承 `Exception` 类
- **常见异常**：`ValueError`、`TypeError`、`KeyError`、`IndexError`、`FileNotFoundError`

---

## 三、官方学习资源

### 官方文档

| 资源 | 链接 | 说明 |
|------|------|------|
| Python 官方文档 | https://docs.python.org/zh-cn/3/ | 中文版，最权威的参考 |
| Python 教程（官方） | https://docs.python.org/zh-cn/3/tutorial/ | 适合入门的官方教程 |
| Python 标准库参考 | https://docs.python.org/zh-cn/3/library/ | 所有内置模块文档 |
| Python 语言参考 | https://docs.python.org/zh-cn/3/reference/ | 语法和语义的完整规范 |
| PEP 索引 | https://peps.python.org/ | Python 增强提案，了解语言设计 |
| PEP 8 代码风格 | https://peps.python.org/pep-0008/ | Python 官方代码规范 |

### 交互式学习

| 资源 | 链接 | 说明 |
|------|------|------|
| Python 官方在线解释器 | https://www.python.org/shell/ | 无需安装，直接在线运行 |
| Jupyter Notebook | https://jupyter.org/ | 交互式编程环境，适合数据分析 |

### 包管理与工具

| 资源 | 链接 | 说明 |
|------|------|------|
| PyPI（包索引） | https://pypi.org/ | 查找和发布 Python 包 |
| pip 文档 | https://pip.pypa.io/en/stable/ | 包管理工具官方文档 |
| venv 文档 | https://docs.python.org/zh-cn/3/library/venv.html | 虚拟环境管理 |

### 主流框架官方文档

| 框架 | 链接 | 用途 |
|------|------|------|
| FastAPI | https://fastapi.tiangolo.com/ | 现代 Web API 框架 |
| Django | https://docs.djangoproject.com/ | 全栈 Web 框架 |
| Flask | https://flask.palletsprojects.com/ | 轻量级 Web 框架 |
| NumPy | https://numpy.org/doc/ | 数值计算 |
| Pandas | https://pandas.pydata.org/docs/ | 数据分析 |
| Requests | https://requests.readthedocs.io/ | HTTP 请求库 |

---

## 四、实战案例

### 案例 1：学生成绩管理系统

**涉及知识点：** 字典、列表、函数、文件读写、异常处理

**功能描述：**
- 添加、删除、查询学生成绩
- 计算平均分、最高分、最低分
- 将数据保存到 JSON 文件，支持持久化

**核心思路：**
```
学生数据结构：{"name": "张三", "scores": {"语文": 90, "数学": 85}}
操作：增删改查 + 统计分析 + JSON 文件持久化
```

---

### 案例 2：命令行天气查询工具

**涉及知识点：** `requests` 库、JSON 解析、命令行参数（`argparse`）、异常处理

**功能描述：**
- 通过命令行输入城市名称
- 调用公开天气 API 获取实时天气
- 格式化输出温度、湿度、天气状况

**核心思路：**
```
argparse 解析命令行参数 → requests 调用 API → json 解析响应 → 格式化输出
```

---

### 案例 3：文件批量重命名工具

**涉及知识点：** `os` 模块、`pathlib`、字符串操作、正则表达式

**功能描述：**
- 扫描指定目录下的所有文件
- 支持按规则批量重命名（如添加前缀、日期、序号）
- 支持过滤特定扩展名

**核心思路：**
```
pathlib.Path 遍历目录 → 正则匹配文件名 → os.rename 批量重命名
```

---

### 案例 4：简单爬虫 + 数据分析

**涉及知识点：** `requests`、`BeautifulSoup`、`Pandas`、`Matplotlib`

**功能描述：**
- 爬取某网站的公开数据（如豆瓣 Top 250 电影）
- 用 Pandas 清洗和分析数据
- 用 Matplotlib 生成可视化图表（评分分布、年份分布等）

**核心思路：**
```
requests 获取 HTML → BeautifulSoup 解析 → Pandas DataFrame 分析 → Matplotlib 可视化
```

---

### 案例 5：异步 Web API 服务

**涉及知识点：** `FastAPI`、`asyncio`、`Pydantic`、RESTful 设计

**功能描述：**
- 用 FastAPI 构建一个 TODO 列表 API
- 支持 CRUD 操作（创建、读取、更新、删除）
- 自动生成 Swagger 接口文档

**核心思路：**
```
Pydantic 定义数据模型 → FastAPI 路由定义 → 内存/数据库存储 → 自动文档生成
```

---

## 五、学习建议

1. **动手优先**：每学一个概念，立刻写代码验证，不要只看不练
2. **读官方文档**：遇到问题先查官方文档，养成查文档的习惯
3. **做项目驱动**：选一个感兴趣的方向，用项目来巩固知识
4. **代码规范**：从一开始就遵循 PEP 8，养成好习惯
5. **版本管理**：每个项目都用 `venv` 隔离环境，用 `git` 管理代码
