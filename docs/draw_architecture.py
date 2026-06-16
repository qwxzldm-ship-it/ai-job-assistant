"""生成技术架构图 PNG"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

plt.rcParams['font.family'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False

fig, ax = plt.subplots(1, 1, figsize=(16, 12))
ax.set_xlim(0, 16)
ax.set_ylim(0, 12)
ax.axis('off')
ax.set_facecolor('#F8F9FA')

def box(ax, x, y, w, h, text, color, text_color='white', fontsize=11, bold=True):
    """绘制圆角矩形"""
    rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15",
                          facecolor=color, edgecolor='#333333', linewidth=1.2, alpha=0.92)
    ax.add_patch(rect)
    weight = 'bold' if bold else 'normal'
    lines = text.split('\n')
    line_h = h / (len(lines) + 1)
    for i, line in enumerate(lines):
        ax.text(x + w/2, y + h - line_h * (i + 0.7), line, ha='center', va='center',
                fontsize=fontsize if i == 0 else fontsize-2, color=text_color, fontweight=weight)

def arrow(ax, x1, y1, x2, y2):
    """绘制箭头"""
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', color='#555555', lw=2.0))

# ==================== 标题 ====================
ax.text(8, 11.5, '智聘未来 · AI智能求职助手 — 技术架构图', ha='center', fontsize=18, fontweight='bold', color='#1A1A2E')

# ==================== 第一层：前端 ====================
ax.text(0.5, 10.5, '前端层', fontsize=10, color='#888888', fontweight='bold')
box(ax, 1, 9.3, 4, 1.0, '步骤一: 上传简历\n简历解析与展示', '#2E86AB')
box(ax, 6, 9.3, 4, 1.0, '步骤二: 匹配岗位\n排名与技能分析', '#2E86AB')
box(ax, 11, 9.3, 4, 1.0, '步骤三: 生成材料\n定制简历+求职信', '#2E86AB')

arrow(ax, 5, 9.8, 6, 9.8)
arrow(ax, 10, 9.8, 11, 9.8)

ax.text(0.5, 9.0, 'Vue 3 + ECharts', fontsize=9, color='#2E86AB')

# ==================== 第二层：API网关 ====================
ax.text(0.5, 8.5, 'API层', fontsize=10, color='#888888', fontweight='bold')
box(ax, 1, 7.5, 4, 1.0, '/api/resume\n上传 · 解析', '#1A5B8C')
box(ax, 6, 7.5, 4, 1.0, '/api/jobs\n匹配 · 搜索', '#1A5B8C')
box(ax, 11, 7.5, 4, 1.0, '/api/materials\n定制简历 · 求职信', '#1A5B8C')

ax.text(0.5, 7.2, 'Flask + flask-cors', fontsize=9, color='#1A5B8C')

# 前端→API 箭头
for cx in [3, 8, 13]:
    arrow(ax, cx, 9.3, cx, 8.5)

# ==================== 第三层：模型 ====================
ax.text(0.5, 6.7, '模型层', fontsize=10, color='#888888', fontweight='bold')

box(ax, 1, 5.5, 4, 1.2, 'resume_parser\nPDF/DOCX → LLM解析\n→ 结构化JSON', '#D4850B')
box(ax, 6, 5.5, 4, 1.2, 'job_matcher\n技能Jaccard + 语义Cosine\n→ 综合排序 Top-K', '#D4850B')
box(ax, 11, 5.5, 4, 1.2, 'material_generator\nLLM定制简历 + 求职信\n→ 纯文本导出', '#D4850B')

ax.text(0.5, 5.2, 'Scikit-learn (Cosine) · OpenAI SDK', fontsize=9, color='#D4850B')

# API→模型 箭头
for cx in [3, 8, 13]:
    arrow(ax, cx, 7.5, cx, 6.7)

# ==================== 第四层：AI服务 ====================
ax.text(0.5, 4.7, 'AI服务层', fontsize=10, color='#888888', fontweight='bold')
box(ax, 3, 3.5, 10, 1.0, 'OpenAI API 兼容协议\nLLM: gpt-4o-mini (解析+生成)    Embedding: text-embedding-3-small (语义匹配)\n支持切换国产模型 (DeepSeek / 智谱 / 扣子)', '#1A1A2E')

ax.text(0.5, 3.2, '模型无关设计 · 统一 API 接口', fontsize=9, color='#1A1A2E')

# 模型→AI 箭头
for cx in [3, 8, 13]:
    arrow(ax, cx, 5.5, cx, 4.5)

# ==================== 第五层：数据 ====================
ax.text(0.5, 3.0, '数据层', fontsize=10, color='#888888', fontweight='bold')
box(ax, 3, 1.8, 3, 1.0, '岗位库\njobs.json\n(20个岗位)', '#2C3E50')
box(ax, 7, 1.8, 3, 1.0, '上传文件\nPDF/DOCX/TXT\n简历存储', '#2C3E50')
box(ax, 11, 1.8, 3, 1.0, '输出材料\n定制简历.txt\n求职信.txt', '#2C3E50')

# ==================== 右侧：匹配算法特写 ====================
ax.text(14.8, 6.3, '匹配算法', fontsize=9, color='#666666', fontweight='bold', rotation=90, va='bottom')

box(ax, 13.8, 3.5, 2.0, 2.5,
    'Score =\n0.4×Jaccard\n+ 0.6×Cosine\n\n技能重叠\n可解释\n+\n语义泛化\n可发现',
    '#C0392B', fontsize=9)

# ==================== 底部说明 ====================
ax.text(8, 0.8, '传统求职 ~2小时/岗  →  智聘未来 ~30秒/岗', ha='center', fontsize=12,
        fontweight='bold', color='#C0392B')
ax.text(8, 0.3, '上传 → 解析 → 匹配 → 定制 → 导出  |  全流程 AI 闭环', ha='center', fontsize=10, color='#666666')

fig.tight_layout()
fig.savefig('architecture.png', dpi=150, bbox_inches='tight', facecolor='#F8F9FA')
print('Done: architecture.png')
