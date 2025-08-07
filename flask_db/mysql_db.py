from contextlib import contextmanager
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base , Mapped, mapped_column

# MySQL 連接設定
DATABASE_URL = "mysql+pymysql://root:123456@localhost/flask_db"
engine = create_engine(DATABASE_URL, echo=True)  # `echo=True` 會輸出 SQL 語句，方便 debug

# 定義 ORM Base
Base = declarative_base()

# 定義資料庫模型
class AppInfo(Base):
    __tablename__ = 'app_info'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    version: Mapped[str] = mapped_column(String(100), nullable=False)
    author: Mapped[str] = mapped_column(String(100), nullable=False)
    remark: Mapped[str] = mapped_column(String(255), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "version": self.version,
            "author": self.author,
            "remark": self.remark,
        }

# 創建數據表
def create_table():
    Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)

@contextmanager
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()