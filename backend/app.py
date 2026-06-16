"""智聘未来 - AI智能求职助手 后端入口"""
from flask import Flask
from flask_cors import CORS
from config import DEBUG, HOST, PORT, UPLOAD_FOLDER
from utils.text_utils import init_tfidf

# 启动时初始化 TF-IDF（基于岗位库）
init_tfidf()

app = Flask(__name__)
CORS(app)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# 注册路由
from routes.resume import resume_bp
from routes.jobs import jobs_bp
from routes.materials import materials_bp

app.register_blueprint(resume_bp, url_prefix="/api/resume")
app.register_blueprint(jobs_bp, url_prefix="/api/jobs")
app.register_blueprint(materials_bp, url_prefix="/api/materials")


@app.route("/api/health")
def health():
    return {"status": "ok", "service": "AI智能求职助手"}


if __name__ == "__main__":
    app.run(debug=DEBUG, host=HOST, port=PORT)
