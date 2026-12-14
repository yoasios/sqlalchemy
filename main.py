from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///./hello.db", echo=True)

session_local = sessionmaker(bind=engine)

db = session_local()

base = declarative_base()


# user = User(name="John")
#db.commit()
# db.add(user)

# class human2 (base):
#     __tablename__ = "human4"
#     name = Column(String, primary_key=True, index=True)
#     age = Column(Integer)
#     gender = Column(String)



base.metadata.create_all(bind=engine)

class car(base):
    __tablename__ = "car"
    name = Column(String, primary_key=True, index=True)
    model = Column(String)
    year = Column(Integer)

car = db.query(car).all()