from datetime import datetime, timedelta, timezone
from flask import Flask
from flask_cors import CORS
from authlib.integrations.flask_client import OAuth
from flask_firebase.bp1_fb import bp as bp1_fb


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your_secret_key'
    app.config['JWT_EXPIRATION_DELTA'] = timedelta(hours=1)

     # 註冊 Blueprint
    app.register_blueprint(bp1_fb)

    CORS(app,supports_credentials=True)
    
    return app
