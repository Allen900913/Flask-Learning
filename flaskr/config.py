# config.py
import os

SECRET_KEY = 'dev'  # 使用環境變數，若無則使用 'dev'
SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(os.getcwd(), 'flaskr.sqlite')
SQLALCHEMY_TRACK_MODIFICATIONS = False
