"""简历上传 & 解析 API"""
from flask import Blueprint, request, jsonify
from models.resume_parser import parse_resume

resume_bp = Blueprint("resume", __name__)


@resume_bp.route("/parse", methods=["POST"])
def parse():
    """上传简历文件，返回结构化解析结果"""
    if "file" not in request.files:
        return jsonify({"error": "未上传文件"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "文件名为空"}), 400

    try:
        result = parse_resume(file)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
