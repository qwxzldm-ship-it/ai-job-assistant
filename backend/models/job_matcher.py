"""岗位匹配：基于语义相似度 + 技能关键词的多维匹配"""
import json
import numpy as np
from typing import Optional
from sklearn.metrics.pairwise import cosine_similarity
from config import JOBS_FILE, LLM_API_KEY, LLM_BASE_URL
from utils.text_utils import get_embedding, extract_skill_keywords


def _load_jobs() -> list:
    with open(JOBS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def get_job_list(keyword: str = "", page: int = 1, size: int = 20) -> dict:
    """分页获取岗位列表，支持关键词过滤"""
    jobs = _load_jobs()
    if keyword:
        kw = keyword.lower()
        jobs = [j for j in jobs
                if kw in j.get("title", "").lower()
                or kw in j.get("description", "").lower()
                or any(kw in s.lower() for s in j.get("skills", []))]

    total = len(jobs)
    start = (page - 1) * size
    end = start + size

    return {
        "total": total,
        "page": page,
        "size": size,
        "jobs": jobs[start:end]
    }


def search_jobs(query: str) -> dict:
    """关键词搜索岗位"""
    return get_job_list(keyword=query, page=1, size=20)


def match_jobs(resume: dict, top_k: int = 10) -> dict:
    """
    基于简历结构化和岗位库做多维匹配:
    1. 技能硬匹配（关键词 Jaccard）
    2. 语义软匹配（文本 embedding 余弦相似度）
    3. 综合排序
    """
    jobs = _load_jobs()

    # 构建简历文本表示
    resume_text = _build_resume_text(resume)
    resume_skills = set(s.lower() for s in (resume.get("skills") or []))

    # 获取简历 embedding
    resume_emb = get_embedding(resume_text)

    results = []
    for job in jobs:
        # 技能硬匹配
        job_skills = set(s.lower() for s in job.get("skills", []))
        skill_overlap = len(resume_skills & job_skills)
        skill_jaccard = skill_overlap / max(len(resume_skills | job_skills), 1)

        # 语义匹配
        job_text = _build_job_text(job)
        job_emb = get_embedding(job_text)
        sem_sim = float(cosine_similarity([resume_emb], [job_emb])[0][0])

        # 综合分数 (权重可调)
        score = 0.4 * skill_jaccard + 0.6 * sem_sim

        results.append({
            "job": job,
            "score": round(score, 4),
            "skill_overlap": list(resume_skills & job_skills),
            "skill_match_rate": round(skill_overlap / max(len(job_skills), 1), 2),
            "semantic_similarity": round(sem_sim, 4)
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return {
        "total_jobs": len(jobs),
        "matched": results[:top_k],
        "resume_skills": list(resume_skills)
    }


def _build_resume_text(resume: dict) -> str:
    parts = []
    if resume.get("skills"):
        parts.append("技能: " + ", ".join(resume["skills"]))
    if resume.get("education"):
        for edu in resume["education"]:
            parts.append(f"教育: {edu.get('school','')} {edu.get('major','')} {edu.get('degree','')}")
    if resume.get("experience"):
        for exp in resume["experience"]:
            parts.append(f"经历: {exp.get('title','')} at {exp.get('company','')} - {exp.get('description','')}")
    if resume.get("projects"):
        for proj in resume["projects"]:
            parts.append(f"项目: {proj.get('name','')} - {proj.get('description','')}")
    if resume.get("summary"):
        parts.append(f"概述: {resume['summary']}")
    return " | ".join(parts)


def _build_job_text(job: dict) -> str:
    parts = [job.get("title", ""), job.get("description", "")]
    parts.append("技能: " + ", ".join(job.get("skills", [])))
    if job.get("requirements"):
        parts.append("要求: " + job["requirements"])
    return " | ".join(parts)
