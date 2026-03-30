from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


db="mysql+pymysql://root:mayureshk%40root@localhost:3306/task_manager"
engine = create_engine(db)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        