"""岗位搜索 & 智能匹配 API"""
from flask import Blueprint, request, jsonify
from models.job_matcher import match_jobs, get_job_list, search_jobs

jobs_bp = Blueprint("jobs", __name__)


@jobs_bp.route("/list", methods=["GET"])
def list_jobs():
    """获取全部岗位列表"""
    keyword = request.args.get("keyword", "")
    page = int(request.args.get("page", 1))
    size = int(request.args.get("size", 20))
    result = get_job_list(keyword, page, size)
    return jsonify(result)


@jobs_bp.route("/match", methods=["POST"])
def match():
    """根据简历结构化数据，返回匹配岗位排序"""
    data = request.get_json()
    if not data or "resume" not in data:
        return jsonify({"error": "请提供简历解析结果"}), 400

    top_k = int(request.args.get("top_k", 10))
    result = match_jobs(data["resume"], top_k)
    return jsonify(result)


@jobs_bp.route("/search", methods=["GET"])
def search():
    """关键词搜索 + 语义扩展"""
    q = request.args.get("q", "")
    if not q:
        return jsonify({"error": "请提供搜索关键词"}), 400
    result = search_jobs(q)
    return jsonify(result)
