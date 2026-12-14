from sqlalchemy import create_engine , Integer , String , Column
from sqlalchemy.orm import Session, declarative_base , sessionmaker 
from fastapi import FastAPI , Depends

app = FastAPI()

engine = create_engine("sqlite:///./hoo.db", echo=True , connect_args={"check_same_thread": False})
session_local = sessionmaker(bind=engine)
Base = declarative_base()

def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()

class human(Base):
    __tablename__ = "human"
    name = Column(String, primary_key=True, index=True)
    age = Column(Integer)
    gender = Column(String)

user = human(name="John", age=30, gender="Male")
Base.metadata.create_all(bind=engine)
db = session_local()

@app.get("/add")
def add_user(db: Session = Depends(get_db)):
    user = human(name="John", age=30, gender="Male")
    db.add(user)
    db.commit()
    return {"msg": "done"}