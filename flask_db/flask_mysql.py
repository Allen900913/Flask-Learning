from flask import Flask, render_template, request, jsonify
from contextlib import contextmanager
from flask_db import create_app
from flask_db.mysql_db import get_db,AppInfo

app = create_app()

@app.route("/", methods=["GET"])
def home():
    return render_template("AppInfo.html")


# 取得所有 AppInfo 記錄
@app.route("/apps", methods=["GET"])
def get_apps():
    with get_db() as session:
        apps = session.query(AppInfo).all()
        return jsonify({"message": "App get successfully!"})

# 新增一筆 AppInfo 記錄
@app.route("/apps", methods=["POST"])
def add_app():
    with get_db() as session:
        data = request.json  
        new_app = AppInfo(
            name=data["name"],
            version=data["version"],
            author=data["author"],
            remark=data.get("remark", "")
        )
        session.add(new_app)
        session.commit()
        return jsonify({"message": "App added successfully!"})

# 更新特定 ID 的 AppInfo 記錄
@app.route("/apps/<int:app_id>", methods=["PUT"])
def update_app(app_id):
    with get_db() as session:
        app = session.query(AppInfo).filter(AppInfo.id == app_id).first()
        
        if not app:
            return jsonify({"error": "App not found!"}), 404

        data = request.json
        app.name = data.get("name", app.name)
        app.version = data.get("version", app.version)
        app.author = data.get("author", app.author)
        app.remark = data.get("remark", app.remark)

        session.commit()
        return jsonify({"message": "App updated successfully!"})

# 刪除特定 ID 的 AppInfo 記錄
@app.route("/apps/<int:app_id>", methods=["DELETE"])
def delete_app(app_id):
    with get_db() as session:
        app = session.query(AppInfo).filter(AppInfo.id == app_id).first()
        
        if not app:
            return jsonify({"error": "App not found!"}), 404

        session.delete(app)
        session.commit()
        return jsonify({"message": "App deleted successfully!"})

if __name__ == "__main__":
    app.run(debug=True)
