"""投递材料生成 API"""
from flask import Blueprint, request, jsonify
from models.material_generator import generate_tailored_resume, generate_cover_letter

materials_bp = Blueprint("materials", __name__)


@materials_bp.route("/tailor-resume", methods=["POST"])
def tailor_resume():
    """根据 JD 定制简历"""
    data = request.get_json()
    if not data or "resume" not in data or "job" not in data:
        return jsonify({"error": "请提供简历和岗位信息"}), 400

    result = generate_tailored_resume(data["resume"], data["job"])
    return jsonify(result)


@materials_bp.route("/cover-letter", methods=["POST"])
def cover_letter():
    """根据 JD 生成求职信"""
    data = request.get_json()
    if not data or "resume" not in data or "job" not in data:
        return jsonify({"error": "请提供简历和岗位信息"}), 400

    result = generate_cover_letter(data["resume"], data["job"])
    return jsonify(result)


@materials_bp.route("/package", methods=["POST"])
def full_package():
    """一键生成完整投递材料包（定制简历 + 求职信）"""
    data = request.get_json()
    if not data or "resume" not in data or "job" not in data:
        return jsonify({"error": "请提供简历和岗位信息"}), 400

    tailored = generate_tailored_resume(data["resume"], data["job"])
    letter = generate_cover_letter(data["resume"], data["job"])
    return jsonify({
        "tailored_resume": tailored,
        "cover_letter": letter,
        "job_title": data["job"].get("title", "")
    })
