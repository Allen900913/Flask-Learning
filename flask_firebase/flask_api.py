from datetime import datetime, timezone
import jwt
from flask import request, jsonify
from flask_firebase import create_app
from flask_firebase.firebase_db import db
from firebase_admin import firestore
from werkzeug.security import check_password_hash, generate_password_hash
from email_validator import validate_email, EmailNotValidError
import firebase_admin
from firebase_admin import credentials, auth

# 初始化 Flask
app = create_app()



@app.route('/')
def index():
    return "Hello, World!"

# ✅ 註冊 API
@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    if not name or not email or not password:
        return jsonify({"message": "Missing required fields"}), 400
    
    # ✅ 檢查 Email 格式
    try:
        validate_email(email)
    except EmailNotValidError as e:
        return jsonify({"message": f"Email 格式錯誤：{str(e)}"}), 400

    existing_user = db.collection('users').where('name', '==', name).stream()
    if next(existing_user, None):
        return jsonify({"message": "User already exists"}), 400

    doc_ref = db.collection('users').document()
    doc_ref.set({
        'id': doc_ref.id,
        'name': name,
        'email': email,
        'password': generate_password_hash(password),
        'created_at': firestore.SERVER_TIMESTAMP
    })

    return jsonify({"message": "Register success", "id": doc_ref.id}), 201

# ✅ 傳統帳號密碼登入 API
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json(force=True)
    name = data.get('name')
    password = data.get('password')

    users = db.collection('users').where('name', '==', name).stream()
    user = next(users, None)

    if not user:
        return jsonify({"message": "User not found"}), 404

    user_data = user.to_dict()
    if not check_password_hash(user_data['password'], password):
        print("❌ 密碼錯誤")
        return jsonify({"message": "Password incorrect"}), 400

    
    # 計算 JWT 到期時間
    exp_time = datetime.now(timezone.utc) + app.config['JWT_EXPIRATION_DELTA']
    exp_timestamp = int(exp_time.timestamp())  # 轉換成 UNIX 時間戳記

    token_data = {
        'user_id': user.id,
        'exp': exp_timestamp
    }

    token = jwt.encode(token_data, app.config['SECRET_KEY'], algorithm='HS256')

    return jsonify({"message": "Login success", "token": token}), 200

@app.route('/logout', methods=['POST'])
def logout():
    return jsonify({"message": "Logout success"}), 200

# ✅ Firebase Auth 登入 API
@app.route('/verify', methods=['POST'])
def verify_token():
    data = request.json
    id_token_str = data.get("idToken")
    print("🔐 收到 idToken：", id_token_str[:30], "...")  # 前 30 字元看一下

    try:
        decoded_token = auth.verify_id_token(id_token_str)
        print("🧩 decoded_token =", decoded_token)  # 🔍 加這行
        uid = decoded_token['uid']
        email = decoded_token.get('email')
        name = decoded_token.get('name')

        # ✅ 檢查是否已有這個 uid
        existing_user = db.collection('users').document(uid).get()

        if existing_user.exists:
            user_id = uid
        else:
            # ✅ 直接用 uid 當作 Firestore 文件 ID
            db.collection('users').document(uid).set({
                'id': uid,
                'name': name,
                'email': email,
                'created_at': firestore.SERVER_TIMESTAMP
            })
            user_id = uid


        # 計算 JWT 到期時間
        exp_time = datetime.now(timezone.utc) + app.config['JWT_EXPIRATION_DELTA']
        exp_timestamp = int(exp_time.timestamp())  # 轉換成 UNIX 時間戳記

        token_data = {
            'user_id': user_id,
            'exp': exp_timestamp
        }

        token = jwt.encode(token_data, app.config['SECRET_KEY'], algorithm='HS256')

        return jsonify({"message": "Login success", "token": token}), 200
    except Exception as e:
        return jsonify({'message': 'invalid token', 'error': str(e)}), 401



if __name__ == '__main__':
    app.run(debug=True)
