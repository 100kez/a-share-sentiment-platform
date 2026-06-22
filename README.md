# A-Share Market Sentiment Platform

> **用图神经网络读懂A股情绪 —— 从海量舆情中自动发现主线、追踪热点传播、揭示机构与散户的认知差。**

市场主线识别与情绪传播分析平台。通过 LLM + GAT（图注意力网络）对研报、股吧、行情等多源数据进行结构化情绪建模，自动识别每日市场主线、追踪情绪传播路径、量化机构-散户认知分歧。

## 核心功能

| 页面 | 路由 | 说明 |
|------|------|------|
| 🏠 **市场总览** | `/` | 情绪温度计、今日主线卡片（Top 5）、板块热力图、分歧排行榜 |
| 📈 **板块分析** | `/sector` `/sector/{code}` | 板块热度排名、情绪动量、机构-散户分歧、个股情绪矩阵 |
| 🔍 **个股透视** | `/stock` `/stock/{code}` | 情绪综合分、情绪-股价双轴图、GAT 关联网络、研报时间线 |
| 🕸️ **情绪传播图** | `/propagation` | D3 力导向图可视化情绪传导、传播路径分析、关键桥梁节点 |
| 🧪 **因子实验室** | `/factors` | 可自定义因子的回测 IC 分析、累计收益曲线 |

## 技术栈

- **后端框架**：FastAPI (Python 3.11+)
- **模板引擎**：Jinja2
- **前端**：原生 HTML/CSS + ECharts 图表
- **图计算**：PyTorch + DGL (GAT 图注意力网络)
- **数据库**（规划）：MongoDB（文档） + ClickHouse（时序） + Neo4j（图）

## 快速开始

```bash
# 克隆仓库
git clone https://github.com/100kez/a-share-sentiment-platform.git
cd a-share-sentiment-platform

# 创建虚拟环境
python3 -m venv .venv
source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动
python main.py
```

访问 **http://localhost:8001** 查看首页仪表盘。

### API 端点

```
GET  /api/v1/market/overview          # 市场总览
GET  /api/v1/market/mainlines?top=5   # 今日主线
GET  /api/v1/sector/list?sort=heat    # 板块排行
GET  /api/v1/sector/{code}            # 板块详情
GET  /api/v1/stock/{code}             # 个股透视
GET  /api/v1/graph/propagation        # 情绪传播图数据
GET  /api/v1/graph/embedding          # GAT 嵌入降维数据
GET  /api/v1/factors/list             # 因子列表
GET  /api/v1/factors/{id}/data        # 因子时序数据
GET  /health                          # 健康检查
```

## 项目结构

```
.
├── main.py              # FastAPI 应用入口
├── mock_data.py         # 模拟数据（Demo 用）
├── requirements.txt     # Python 依赖
├── PRD.md               # 产品需求文档
├── templates/           # Jinja2 模板
│   ├── base.html        # 全局布局
│   ├── index.html       # 首页仪表盘
│   ├── sector.html      # 板块详情
│   ├── sector_list.html # 板块列表
│   ├── stock.html       # 个股透视
│   ├── stock_list.html  # 个股搜索
│   ├── propagation.html # 情绪传播图
│   └── factors.html     # 因子实验室
├── static/              # 静态资源
└── PRD.md               # 产品需求文档（含界面线框图）
```

## 核心指标

| 指标 | 说明 |
|------|------|
| **SHS** (Sector Heat Score) | 板块热度分 = 声量 × 情绪强度 × GAT传播度 |
| **IRD** (Inst-Retail Divergence) | 机构-散户认知差，分歧本身是交易信号 |
| **SM** (Sentiment Momentum) | 情绪动量，正值=改善，负值=恶化 |
| **LS** (Leader Score) | 龙头识别分 = GAT入度 × 热度 × 相对强度 × 机构关注 |

## 状态

🚧 **MVP v1.0** — 前端 Demo 已完成，数据层和 GAT 推理层接入中。

完整 PRD 见 [PRD.md](./PRD.md)。
