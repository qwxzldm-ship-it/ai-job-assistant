"""文本处理工具：TF-IDF embedding + 关键词提取"""
import json
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from config import JOBS_FILE

_tfidf = None
_job_texts = []


def init_tfidf():
    """在应用启动时调用，基于岗位库初始化 TF-IDF"""
    global _tfidf, _job_texts
    with open(JOBS_FILE, "r", encoding="utf-8") as f:
        jobs = json.load(f)

    _job_texts = []
    for job in jobs:
        parts = [job.get("title", ""), job.get("description", "")]
        parts.append(" ".join(job.get("skills", [])))
        parts.append(job.get("requirements", ""))
        _job_texts.append(" ".join(parts))

    _tfidf = TfidfVectorizer(max_features=512, analyzer='char_wb', ngram_range=(2, 4))
    _tfidf.fit(_job_texts)


def get_embedding(text: str) -> np.ndarray:
    """TF-IDF 向量（本地，无需 API）"""
    global _tfidf
    if _tfidf is None:
        init_tfidf()
    text = text[:4000]
    vec = _tfidf.transform([text]).toarray()[0].astype(np.float32)
    # 归一化
    norm = np.linalg.norm(vec)
    if norm > 0:
        vec = vec / norm
    return vec


def extract_skill_keywords(text: str) -> list:
    """从文本中提取技能关键词（规则匹配）"""
    common_skills = {
        "python", "java", "javascript", "typescript", "go", "rust", "c++", "c#",
        "react", "vue", "angular", "node.js", "django", "flask", "spring", "fastapi",
        "mysql", "postgresql", "mongodb", "redis", "elasticsearch", "oracle",
        "docker", "kubernetes", "aws", "azure", "gcp", "linux", "git",
        "机器学习", "深度学习", "自然语言处理", "计算机视觉", "大模型", "NLP", "CV",
        "数据分析", "数据挖掘", "数据可视化", "sql", "hadoop", "spark", "pandas",
        "产品设计", "项目管理", "敏捷开发", "scrum", "需求分析",
        "pytorch", "tensorflow", "transformer", "bert", "llm",
        "html", "css", "webpack", "vite", "sass",
        "figma", "sketch", "axure", "用户研究",
    }
    text_lower = text.lower()
    found = [s for s in common_skills if s.lower() in text_lower]
    return found
