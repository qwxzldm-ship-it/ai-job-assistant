# MVP设计文档

## 产品定位

**智聘未来** — AI智能求职助手：从简历出发，智能匹配岗位，一键生成投递材料。

## 用户流程

```
上传简历(PDF/DOCX/TXT)
    ↓
LLM解析 → 结构化简历信息
    ↓
语义匹配 → 岗位库排序(Top-K)
    ↓
选择意向岗位
    ↓
LLM生成 → 定制简历 + 求职信
    ↓
下载投递材料包
```

## MVP范围

### 已实现（Phase 1）
- [x] 简历上传 & LLM结构化解析
- [x] Mock岗位库（20个覆盖多行业）
- [x] 多维岗位匹配（技能Jaccard + 语义Cosine）
- [x] 定制简历生成
- [x] 求职信生成
- [x] 一键材料包下载

### 后续可扩展
- [ ] 简历优化建议（评分、改进点）
- [ ] 岗位趋势分析（ECharts仪表盘）
- [ ] 面试模拟器
- [ ] 真实岗位API接入
- [ ] 用户系统 + 历史记录

## 技术栈

| 层 | 技术 |
|---|---|
| 前端 | Vue 3 + ECharts |
| 后端 | Flask + flask-cors |
| AI | OpenAI API（LLM + Embedding） |
| 匹配 | scikit-learn cosine_similarity |

## API接口

| 方法 | 路径 | 说明 |
|---|---|---|
| POST | /api/resume/parse | 上传文件，返回结构化简历 |
| GET | /api/jobs/list | 岗位列表（分页+筛选） |
| POST | /api/jobs/match | 简历 vs 岗位库匹配 |
| GET | /api/jobs/search | 关键词搜索岗位 |
| POST | /api/materials/tailor-resume | 定制简历 |
| POST | /api/materials/cover-letter | 生成求职信 |
| POST | /api/materials/package | 一键生成完整材料包 |
| GET | /api/health | 健康检查 |
