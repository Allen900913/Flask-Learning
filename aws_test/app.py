from flask import Flask, request, jsonify
import firebase_admin
from firebase_admin import credentials, firestore
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # 自動幫所有 route 加上 CORS headers


# 初始化 Firebase（避免重複）

cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

@app.route('/add-data', methods=['POST'])
def add_data():
    try:
        # 可傳入 JSON，例如 {"doc_id": "mydoc"}，否則使用預設
        data = request.get_json()
        doc_id = data.get('doc_id', 'default_doc')
        field_name = data.get('field', 'counter')  # 預設欄位名稱是 count

        doc_ref = db.collection('test-api').document(doc_id)
        doc = doc_ref.get()

        if doc.exists:
            current_data = doc.to_dict()
            current_value = current_data.get(field_name, 0)
            doc_ref.update({field_name: current_value + 1})
        else:
            doc_ref.set({field_name: 1})

        return jsonify({"status": "success", "message": f"{field_name} incremented", "id": doc_ref.id}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
