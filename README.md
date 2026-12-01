# ✈️ TripMate AI — 基于 LangGraph 的多智能体旅行规划助手

一个开源 AI 旅行规划项目，可将自然语言描述的出行需求转换为实用的旅行方案，包括航班建议、酒店推荐和每日行程。项目使用 LangGraph、LangChain 和 FastAPI 构建多智能体工作流。

## 为什么开发这个项目？

规划旅行通常需要在多个网站、工具和表格之间来回切换。本项目通过 LangGraph 工作流统一协调以下智能体，将这些步骤整合到同一个使用流程中：

- 航班搜索智能体
- 酒店搜索智能体
- 行程规划智能体
- 最终回复智能体

## 功能特点

- ✈️ 使用 AviationStack 查询航班信息
- 🏨 使用 Tavily 搜索酒店推荐
- 🧠 使用 LangGraph 编排多智能体工作流
- 📝 生成结构化旅行行程
- 🌐 FastAPI 后端与 Next.js 网页前端
- 💾 使用 PostgreSQL 持久化对话状态
- ⚡ 使用 Groq 大语言模型生成回复

## 技术栈

- Python 3.11（推荐）
- FastAPI
- Next.js、React 和 TypeScript 前端
- LangGraph
- LangChain
- Groq 大语言模型
- PostgreSQL
- Tavily API
- AviationStack API
- Unsplash API

## 项目结构

```text
.
├── app.py                # FastAPI 应用入口
├── backend.py            # LangGraph 旅行规划工作流
├── requirements.txt      # Python 依赖清单
├── Dockerfile            # 后端容器构建与启动配置
├── .dockerignore         # Docker 构建时忽略的文件
├── frontend/             # Next.js 前端项目
└── tools/                # 航班、网页搜索和图片接口集成
```

## 环境要求

在本地运行前，请准备：

- Python 3.11（推荐，与 Docker 环境一致）
- Node.js 和 npm（用于运行前端）
- 可正常连接的 PostgreSQL 数据库；当前后端连接配置默认要求 SSL
- 以下服务的 API 密钥：
  - Groq
  - Tavily
  - AviationStack
  - Unsplash（用于图片查询）

## 环境变量

在项目根目录创建 `.env` 文件，填写以下配置：

```env
DATABASE_URL=postgresql://user:password@your-database-host:5432/travel_db
GROQ_API_KEY=你的_Groq_API_密钥
AVIATIONSTACK_API_KEY=你的_AviationStack_API_密钥
TAVILY_API_KEY=你的_Tavily_API_密钥
UNSPLASH_ACCESS_KEY=你的_Unsplash_访问密钥
DEFAULT_ORIGIN_IATA=DAC
```

`DEFAULT_ORIGIN_IATA` 用于设置默认出发机场的 IATA 代码。请将示例中的数据库地址和密钥替换为实际值，不要将 `.env` 提交到代码仓库。

## 安装依赖

在项目根目录创建 Python 虚拟环境：

```bash
python -m venv .venv
```

Windows PowerShell 下激活环境：

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS 或 Linux 下激活环境：

```bash
source .venv/bin/activate
```

安装后端依赖：

```bash
pip install -r requirements.txt
```

## 运行项目

在项目根目录启动 FastAPI 后端：

```bash
python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

后端启动后，可访问：

- 健康检查：<http://127.0.0.1:8000/health>
- 交互式接口文档：<http://127.0.0.1:8000/docs>

另开一个终端，安装前端依赖并启动前端：

```bash
cd frontend
npm install
npm run dev
```

在浏览器中打开 <http://localhost:3000>。前端默认连接 `http://localhost:8000` 后端。

## API 接口

- `GET /health`：检查后端运行状态
- `POST /api/travel/plan`：提交旅行规划请求

请求示例（在接口文档中也可直接测试）：

```http
POST /api/travel/plan
Content-Type: application/json

{
  "user_input": "帮我规划一次为期 3 天、预算为 1200 美元的东京旅行"
}
```

## 工作流程

1. 用户提交旅行需求。
2. 航班智能体收集相关航班信息。
3. 酒店智能体搜索住宿建议。
4. 行程智能体制定实用的旅行计划。
5. 最终回复智能体整理结果，生成完整的回复。

## 参与贡献

欢迎改进应用、添加旅行功能或修复问题：

1. 复刻（Fork）本仓库。
2. 创建功能分支。
3. 完成修改。
4. 提交拉取请求（Pull Request）。

## 致谢

本项目借助大语言模型工具和旅行相关 API 构建，旨在展示如何将 LangGraph 智能体应用于实际场景。
