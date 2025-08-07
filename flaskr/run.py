from flask import Flask, flash, render_template, request, redirect, url_for, session, jsonify
from flaskr import create_app, db
from flaskr.db import User, Post
from werkzeug.security import check_password_hash, generate_password_hash
import jwt
import datetime
from flaskr.config import SECRET_KEY  # 直接從 config.py 導入 SECRET_KEY

app = create_app()

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template('index.html', posts=posts)

# 註冊視圖
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        error = None

        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            error = "該使用者名稱已存在，請換一個！"

        if not password:
            error = "密碼是必填的！"

        if error:
            flash(error)
            return render_template('register.html')

        new_user = User(username=username, password_hash = generate_password_hash(password))

        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for('login'))

    return render_template('register.html')


# 登入視圖
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()
        if not user or not check_password_hash(user.password_hash, password):
            flash("用戶不存在或密碼錯誤！")
            return render_template('login.html')

        # 創建 JWT token，有效期為 1 小時
        token = jwt.encode(
            {'user_id': user.id, 'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=1)},
            SECRET_KEY, algorithm='HS256'
        )

        # 返回 JSON 格式的 token
        return jsonify({'token': token})

    return render_template('login.html')


# **登出視圖**
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


@app.route('/success/<name>')
def success(name):
    return f"歡迎 {name} 登入成功！"

if __name__ == '__main__':
    app.run(debug=True)
