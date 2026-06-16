"""投递材料生成：定制简历 + 求职信（LLM）"""
from openai import OpenAI
from config import LLM_API_KEY, LLM_BASE_URL, LLM_MODEL

client = OpenAI(api_key=LLM_API_KEY, base_url=LLM_BASE_URL)

TAILOR_RESUME_PROMPT = """你是一个专业简历优化师。根据目标岗位JD，调整候选人的简历内容，使其更贴合岗位要求。

规则：
1. 保留真实信息，只调整表述侧重点
2. 将与JD相关的技能和经历提前、展开
3. 用JD中的关键词替换简历中的同义词
4. 删除与岗位无关的内容
5. 为每个经历添加量化的成果描述（如果没有的话）

输出纯文本格式的优化后简历，不要使用Markdown。"""

COVER_LETTER_PROMPT = """你是一个专业求职顾问。根据候选人的简历和目标岗位，撰写一封求职信。

要求：
1. 300-500字
2. 分三段：自我介绍与求职动机 / 核心优势与匹配度 / 职业规划与期待
3. 语气专业真诚，不浮夸
4. 体现对目标公司和岗位的了解
5. 用具体事例支撑能力描述

输出纯文本，不要使用Markdown。"""


def generate_tailored_resume(resume: dict, job: dict) -> dict:
    """根据 JD 优化简历"""
    resume_text = _format_resume(resume)
    job_text = _format_job(job)

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": TAILOR_RESUME_PROMPT},
            {"role": "user", "content": f"【原始简历】\n{resume_text}\n\n【目标岗位】\n{job_text}"}
        ],
        temperature=0.3,
        max_tokens=2000
    )

    return {
        "tailored_resume": response.choices[0].message.content,
        "original_skills": resume.get("skills", []),
        "job_skills": job.get("skills", []),
    }


def generate_cover_letter(resume: dict, job: dict) -> dict:
    """根据简历和 JD 生成求职信"""
    resume_text = _format_resume(resume)
    job_text = _format_job(job)

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": COVER_LETTER_PROMPT},
            {"role": "user", "content": f"【简历信息】\n{resume_text}\n\n【目标岗位】\n{job_text}"}
        ],
        temperature=0.5,
        max_tokens=1500
    )

    candidate_name = resume.get("name", "尊敬的招聘经理")
    return {
        "cover_letter": response.choices[0].message.content,
        "candidate": candidate_name,
        "job_title": job.get("title", ""),
        "company": job.get("company", "")
    }


def _format_resume(resume: dict) -> str:
    parts = []
    if resume.get("name"):
        parts.append(f"姓名: {resume['name']}")
    if resume.get("email"):
        parts.append(f"邮箱: {resume['email']}")
    if resume.get("education"):
        parts.append("教育背景:")
        for edu in resume["education"]:
            parts.append(f"  - {edu.get('school','')} | {edu.get('major','')} | {edu.get('degree','')} | {edu.get('start_year','')}-{edu.get('end_year','')}")
    if resume.get("skills"):
        parts.append(f"技能: {', '.join(resume['skills'])}")
    if resume.get("experience"):
        parts.append("工作/实习经历:")
        for exp in resume["experience"]:
            parts.append(f"  - {exp.get('title','')} @ {exp.get('company','')} | {exp.get('duration','')}")
            parts.append(f"    {exp.get('description','')}")
    if resume.get("projects"):
        parts.append("项目经历:")
        for proj in resume["projects"]:
            parts.append(f"  - {proj.get('name','')}: {proj.get('description','')}")
    return "\n".join(parts)


def _format_job(job: dict) -> str:
    parts = []
    if job.get("title"):
        parts.append(f"岗位: {job['title']}")
    if job.get("company"):
        parts.append(f"公司: {job['company']}")
    if job.get("description"):
        parts.append(f"描述: {job['description']}")
    if job.get("requirements"):
        parts.append(f"要求: {job['requirements']}")
    if job.get("skills"):
        parts.append(f"技能: {', '.join(job['skills'])}")
    return "\n".join(parts)
