from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from dotenv import load_dotenv
import os
import uuid

from parser import parse_cams_pdf
from analyzer import analyze_portfolio
from nav_fetcher import enrich_with_live_nav
from ai_analyzer import generate_ai_analysis

load_dotenv()

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"status": "error", "message": "No file provided"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"status": "error", "message": "No file selected"}), 400

    if not file.filename.lower().endswith(".pdf"):
        return jsonify(
            {"status": "error", "message": "Only PDF files are allowed"}
        ), 400

    filename = f"{uuid.uuid4().hex}_{file.filename}"
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    try:
        parsed_data = parse_cams_pdf(filepath)
        analyzed_data = analyze_portfolio(parsed_data)
        enriched_data = enrich_with_live_nav(analyzed_data)
        ai_result = generate_ai_analysis(enriched_data)
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

    return jsonify(
        {
            "status": "success",
            "filename": filename,
            "data": enriched_data,
            "ai_analysis": ai_result,
        }
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
