from datetime import datetime  # 引入 datetime 模組
from flask import current_app
from flask_sqlalchemy import SQLAlchemy
import click
from werkzeug.security import generate_password_hash , check_password_hash


db = SQLAlchemy()

def init_app(app):
    db.init_app(app)
    app.teardown_appcontext(close_db)

def close_db(exception=None):
    db.session.remove()

# 定義資料表的 class
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # 定義主鍵欄位
    username = db.Column(db.String(80), unique=True, nullable=False)  # 使用者名稱
    password_hash = db.Column(db.String(120), nullable=False)  # 密碼
    posts = db.relationship('Post', backref='author', lazy=True)  # 一對多關聯


class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # 定義主鍵欄位
    title = db.Column(db.String(120), nullable=False)  # 文章標題
    body = db.Column(db.Text, nullable=False)  # 文章內容
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)  # 改用 datetime.utcnow()
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)  # 外鍵，連結到 User 資料表

    def __repr__(self):
        return f'<Post {self.title}>'

def init_db():
    db.create_all()

@click.command('init-db')
def init_db_command():
    """CLI 命令：初始化資料庫，清除現有資料並建立新表格"""
    init_db()
    click.echo('Initialized the database.')
