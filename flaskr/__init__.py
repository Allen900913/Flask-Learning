import os
from flask import Flask
from .db import db  # 正確地導入 db 物件
from flaskr.auth import bp as auth_bp  # ✅ 確保這裡導入 Blueprint


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)

    # 設定應用程式配置
    app.config.from_mapping(
        SECRET_KEY='dev',
        SQLALCHEMY_DATABASE_URI='sqlite:///' + os.path.join(app.instance_path, 'flaskr.sqlite'),
        SQLALCHEMY_TRACK_MODIFICATIONS = False
    )

    # 如果有提供 test_config，就加載它
    if test_config is None:
        app.config.from_pyfile('config.py', silent=True)
    else:
        app.config.from_mapping(test_config)

    # 確保實例資料夾存在
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # 註冊 Blueprint
    app.register_blueprint(auth_bp)  # ✅ 註冊 auth Blueprin

    # 初始化 db
    db.init_app(app)

    return app
