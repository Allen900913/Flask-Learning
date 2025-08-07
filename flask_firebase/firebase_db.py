import firebase_admin
from firebase_admin import credentials, firestore

# 初始化 Firebase Admin SDK
if not firebase_admin._apps:
        cred = credentials.Certificate("flask_firebase/firebase_key.json")
        firebase_admin.initialize_app(cred)

# 獲取 Firestore 客戶端
db = firestore.client()
