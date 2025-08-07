from flask import Flask, render_template, request, jsonify
from contextlib import contextmanager
from mysql_db import Session, AppInfo , create_table

app = Flask(__name__)

@contextmanager
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()

create_table()

@app.route("/", methods=["GET"])
def home():
    return render_template("AppInfo.html")


@app.route("/apps", methods=["POST"])
def add_app():
    data = request.json  # 取得前端發送的 JSON 資料

    if not data:
        return jsonify({"error": "請求內容無效"}), 400

    new_app = AppInfo(
        name=data.get("name", "Unnamed App"),
        version=data.get("version", "Unknown"),
        author=data.get("author", "Anonymous"),
        remark=data.get("remark", "No remarks")
    )

    with get_db() as session:
        session.add(new_app)
        session.commit()

    return jsonify({"message": "App added successfully!"})

if __name__ == "__main__":
    app.run(debug=True)