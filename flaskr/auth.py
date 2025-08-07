import functools
import jwt
from flask import Blueprint, flash, g, redirect, render_template, request, session, url_for
from flask import current_app as app
from . import db
from .db import User, Post

bp = Blueprint('auth', __name__, url_prefix='/auth')

# 載入已登入的用戶
@bp.before_app_request
def load_logged_in_user():
    token = request.headers.get('Authorization')  # 假設 token 在 Authorization header 裡
    if token:
        try:
            # 移除 "Bearer " 字串並解碼 token
            token = token.replace("Bearer ", "")
            payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            user_id = payload['user_id']
            g.user = User.query.get(user_id)
        except jwt.ExpiredSignatureError:
            flash("Token 已過期，請重新登入。")
            g.user = None
        except jwt.InvalidTokenError:
            flash("無效的 Token。")
            g.user = None
    else:
        g.user = None

# 裝飾器: login_required (確保用戶已登入)
def login_required(view):
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if g.user is None:
            return redirect(url_for('auth.login'))
        return view(**kwargs)

    return wrapped_view


# 創建 post
@bp.route('/post', methods=['GET', 'POST'])
@login_required
def create_post():
    if request.method == 'POST':
        title = request.form.get('title')
        body = request.form.get('body')

        new_post = Post(title=title, body=body, author=g.user)
        db.session.add(new_post)
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('post.html')
