# 智聘未来 — AI 智能求职助手

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-green.svg)](https://flask.palletsprojects.com/)
[![Vue](https://img.shields.io/badge/Vue-3.x-brightgreen.svg)](https://vuejs.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> 上传简历 → 智能匹配岗位 → 一键生成投递材料（定制简历 + 求职信）

智联招聘首届全国 AI 创新大赛参赛作品。基于 Flask + Vue 3 + DeepSeek LLM 构建，集成 TF-IDF 语义匹配与 Jaccard 技能匹配混合打分引擎。

![技术架构](docs/architecture.png)

---

## ✨ 功能亮点

- 📄 **简历智能解析** — 支持 PDF / DOCX / TXT，LLM 提取结构化信息（姓名、技能、项目经历、求职意向等）
- 🎯 **多维岗位匹配** — Jaccard 技能集相似度（0.4）+ TF-IDF 文本余弦相似度（0.6）混合打分，本地计算零 API 依赖
- 🤖 **LLM 材料生成** — DeepSeek API 驱动，一键生成定制简历 + 求职信，Prompt 工程优化
- 📊 **可视化匹配分析** — ECharts 柱状图展示岗位匹配度排名
- 📦 **一键下载材料包** — 前端直接生成 TXT 文件下载
- 🏙️ **55 个真实岗位** — 覆盖南京/苏州/北上广深，Python 后端 / AI / 全栈 / 数据多方向

---

## 🚀 快速启动

### 环境要求

- Python 3.10+
- DeepSeek API Key（[免费注册](https://platform.deepseek.com)）

### 1. 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

### 2. 配置 API Key

```bash
# 创建 .env 文件
echo LLM_API_KEY=sk-your-key-here > .env
echo LLM_BASE_URL=https://api.deepseek.com/v1 >> .env
echo LLM_MODEL=deepseek-chat >> .env
```

### 3. 启动后端

```bash
python app.py
```

### 4. 打开前端

浏览器打开 `frontend/index.html`，上传简历即可使用。

---

## 🏗️ 技术架构

```
frontend/ (Vue 3 + ECharts)
    │
    ▼
backend/ (Flask RESTful API)
    ├── routes/resume.py      → 简历解析 API
    ├── routes/jobs.py        → 岗位匹配 & 搜索 API
    ├── routes/materials.py   → 材料生成 API
    │
    ├── models/resume_parser.py       → LLM 简历解析
    ├── models/job_matcher.py         → 混合匹配引擎
    ├── models/material_generator.py  → LLM 材料生成
    │
    ├── utils/text_utils.py   → TF-IDF 向量化 & 技能提取
    ├── data/jobs.json        → 岗位库（55个）
    └── config.py             → 全局配置
```

| 层 | 技术选型 |
|---|---|
| 前端 | Vue 3 CDN + ECharts 5 |
| 后端 | Flask 3.x + flask-cors |
| AI / LLM | DeepSeek API（OpenAI 兼容协议） |
| 匹配引擎 | scikit-learn TF-IDF + Cosine + Jaccard |
| 简历解析 | PyPDF2 + python-docx |

---

## 📡 API 接口

| 方法 | 路径 | 说明 |
|---|---|---|
| `POST` | `/api/resume/parse` | 上传简历文件（multipart），返回结构化 JSON |
| `GET` | `/api/jobs/list` | 岗位列表（分页 + 关键词筛选） |
| `POST` | `/api/jobs/match` | 简历 vs 岗位库智能匹配 |
| `GET` | `/api/jobs/search` | 关键词搜索岗位 |
| `POST` | `/api/materials/tailor-resume` | 根据 JD 定制简历 |
| `POST` | `/api/materials/cover-letter` | 生成求职信 |
| `POST` | `/api/materials/package` | 一键生成完整投递材料包 |
| `GET` | `/api/health` | 健康检查 |

---

## 📂 项目结构

```
├── backend/
│   ├── app.py                # Flask 入口
│   ├── config.py             # 全局配置
│   ├── requirements.txt      # Python 依赖
│   ├── .env                  # API Key（不提交）
│   ├── routes/               # API 路由层
│   │   ├── resume.py
│   │   ├── jobs.py
│   │   └── materials.py
│   ├── models/               # 业务模型层
│   │   ├── resume_parser.py
│   │   ├── job_matcher.py
│   │   └── material_generator.py
│   ├── utils/
│   │   └── text_utils.py     # TF-IDF + 技能提取
│   └── data/
│       ├── jobs.json         # 岗位库（55个）
│       └── test_resume.txt   # 测试简历
├── frontend/
│   └── index.html            # Vue 3 单页应用
├── docs/
│   ├── architecture.png      # 技术架构图
│   ├── MVP设计文档.md
│   └── 技术架构图.md
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🧪 测试

```bash
# 启动后端后，运行完整流程测试
curl -X POST http://localhost:5000/api/resume/parse \
  -F "file=@backend/data/test_resume.txt"

# 查看岗位匹配结果
curl -X POST http://localhost:5000/api/jobs/match?top_k=5 \
  -H "Content-Type: application/json" \
  -d '{"resume":{"skills":["Python","Flask"],"target_job":"Python后端开发"}}'
```

---

## 🔮 后续可扩展

- [ ] 真实岗位 API 接入（Boss直聘/猎聘/智联）
- [ ] 用户系统 + 历史记录持久化
- [ ] 简历优化建议（评分 + 改进点）
- [ ] 面试模拟器（LLM 对话）
- [ ] 多 Agent 协作架构（参考 BettaFish ForumEngine 模式）
- [ ] Docker 一键部署

---

## 📄 License

MIT License © 2026

---

> 🤖 本项目为智联招聘首届全国 AI 创新大赛参赛作品，由个人独立开发完成。
> 所有代码、数据及运行记录均可通过邮箱发送确认。
