"""简历解析：从 PDF/DOCX 提取结构化信息（LLM）"""
import os
from openai import OpenAI
from config import LLM_API_KEY, LLM_BASE_URL, LLM_MODEL, UPLOAD_FOLDER

client = OpenAI(api_key=LLM_API_KEY, base_url=LLM_BASE_URL)

RESUME_PROMPT = """你是一个专业的简历解析器。从以下简历文本中提取结构化信息，返回JSON格式。

要求提取的字段：
- name: 姓名
- email: 邮箱
- phone: 电话
- education: [{school, degree, major, start_year, end_year}]
- skills: [技能列表，如 Python, React, 数据分析]
- experience: [{company, title, duration, description}]
- projects: [{name, description, tech_stack}]
- target_job: 求职意向（岗位类型）
- target_city: 期望城市
- summary: 一句话总结候选人的核心优势

只返回JSON，不要额外文字。如果某字段未找到，设为null或空数组。"""


def extract_text(file) -> str:
    """从上传文件中提取文本"""
    filename = file.filename.lower()
    content = file.read()

    if filename.endswith(".pdf"):
        from PyPDF2 import PdfReader
        import io
        reader = PdfReader(io.BytesIO(content))
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    elif filename.endswith(".docx"):
        from docx import Document
        import io
        doc = Document(io.BytesIO(content))
        return "\n".join(p.text for p in doc.paragraphs)

    elif filename.endswith(".txt"):
        return content.decode("utf-8", errors="replace")

    else:
        raise ValueError(f"不支持的文件格式: {filename}")


def parse_resume(file) -> dict:
    """解析简历文件，返回结构化 JSON"""
    text = extract_text(file)

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": RESUME_PROMPT},
            {"role": "user", "content": text[:8000]}
        ],
        response_format={"type": "json_object"},
        temperature=0.1
    )

    import json
    result = json.loads(response.choices[0].message.content)
    result["raw_text"] = text[:2000]
    result["file_name"] = file.filename
    return result


def parse_resume_text(text: str) -> dict:
    """从纯文本解析简历（供内部调用，不上传文件）"""
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": RESUME_PROMPT},
            {"role": "user", "content": text[:8000]}
        ],
        response_format={"type": "json_object"},
        temperature=0.1
    )
    import json
    return json.loads(response.choices[0].message.content)
