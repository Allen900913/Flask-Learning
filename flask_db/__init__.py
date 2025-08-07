from datetime import timedelta
from flask import Flask
from flask_cors import CORS
from flask_db.mysql_db import create_table


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your_secret_key'
    app.config['TOKEN_LIFETIME'] = timedelta(minutes=1)

    CORS(app)

    create_table()
    
    return app
