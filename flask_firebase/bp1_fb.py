from flask import Blueprint, jsonify, request, g , current_app as app
import jwt
from werkzeug.security import generate_password_hash
from flask_firebase.firebase_db import db
from functools import wraps

bp = Blueprint('bp1_fb', __name__ , url_prefix='/bp1_fb')

@bp.before_request
def token_verify():
    if request.method == 'OPTIONS':
        return '', 200  # 讓 CORS 預檢請求通過

    token = request.headers.get('Authorization')
    if not token:
        return jsonify({"message": "Token 不存在"}), 401

    try:
        token = token.replace("Bearer ", "")
        payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
        user_id = payload['user_id']
        user_doc = db.collection('users').document(user_id).get()

        if not user_doc.exists:
            return jsonify({"message": "使用者不存在"}), 401

        g.user_id = user_doc.id

    except jwt.ExpiredSignatureError:
        return jsonify({"message": "Token 已過期，請重新登入"}), 401
    except jwt.InvalidTokenError:
        return jsonify({"message": "無效的 Token"}), 401

@bp.route('/get_users', methods=['GET'])
def get_users():
    users_ref = db.collection('users').stream()
    users = []

    for user in users_ref:
        user_data = user.to_dict()
        user_data['id'] = user.id  # 把 Firestore 的文件 ID 也一起傳回去
        users.append(user_data)

    return jsonify(users), 200


@bp.route('/update_user', methods=['PUT'])
def update_user():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    update_data = {}
    if name:
        update_data['name'] = name
    if email:
        update_data['email'] = email
    if password:
        update_data['password'] = generate_password_hash(password)

    # ✅ 用 g.user['id'] 拿到該用戶的 document ID
    user_ref = db.collection('users').document(g.user_id)

    # ✅ 更新 Firestore 文件
    user_ref.update(update_data)

    return jsonify({"message": "User updated"}), 200


@bp.route('/delete_user/<user_name>', methods=['DELETE'])
def delete_user(user_name):
    user_ref = db.collection('users').where('name', '==', user_name).stream()
    user = next(user_ref, None)
    user.delete()

    return jsonify({"message": "User deleted"}), 200


# def token_required(f):
#     @wraps(f)
#     def decorated(*args, **kwargs):
#         token = request.headers.get('Authorization')
#         if not token:
#             return jsonify({"message": "Token 不存在"}), 401
#         try:
#             token = token.replace("Bearer ", "")
#             payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
#             user_id = payload['user_id']
#             user_doc = db.collection('users').document(user_id).get()

#             if not user_doc.exists:
#                 return jsonify({"message": "使用者不存在"}), 401

#             g.user = user_doc.to_dict()
#             g.user['id'] = user_doc.id

#         except jwt.ExpiredSignatureError:
#             return jsonify({"message": "Token 已過期"}), 401
#         except jwt.InvalidTokenError:
#             return jsonify({"message": "無效的 Token"}), 401

#         return f(*args, **kwargs)
#     return decorated