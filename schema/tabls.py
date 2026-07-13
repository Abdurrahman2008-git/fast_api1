from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column,String,Integer
from passlib.context import CryptContext

pwd_context=CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


class Bass(DeclarativeBase):
    creat_at="Abdur Rahman"

class User(Bass):
    __tablename__="userses"

    name=Column(String)
    id=Column(Integer,primary_key=True)
    s_class=Column(String)

class User_auth(Bass):
    __tablename__="user_reg"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    email=Column(String,nullable=False)
    password=Column(String,nullable=False)
