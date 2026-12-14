from fastapi import FastAPI , Depends , HTTPException , requests
from pydantic import BaseModel
from sqlalchemy import Column , Integer , String , create_engine
from sqlalchemy.orm import Session, declarative_base , sessionmaker

app = FastAPI()

engine = create_engine("sqlite:///./hello.db" , echo=True , connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine , autocommit=False , autoflush=False)
db = SessionLocal()
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class human(Base):
    __tablename__ = "human"
    name = Column(String , primary_key = True , index = True)
    age = Column(Integer)

Base.metadata.create_all(bind=engine)

@app.get("/mm")
def t():
    return {"msg" : "hello world"}


@app.get("/hello/{add}/{ageu}")
def add(add : str , ageu : int , db : Session = Depends(get_db)):
    user = human(name = add , age = ageu)
    db.add(user)
    db.commit()
    users = db.query(human).all()
    return {"msg" : users}

@app.get("/del")
def read_users(db: Session = Depends(get_db)):
    db.query(human).delete()
    db.commit()
    return {"msg" : "Users deleted"}
