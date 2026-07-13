from pydantic import BaseModel,EmailStr,Field


class Users(BaseModel):

    name:str
    s_class:str

class userResponse(BaseModel):
    name:str
    id:int
    s_class:str


#usr reagistion

class User_reg(BaseModel):
    name:str
    email:EmailStr
    password:str=Field(
        min_length=8,
        max_length=32
    )

class User_reg_response(BaseModel):
    id:int
    name:str
    email:EmailStr

class User_log(BaseModel):
    email:EmailStr
    password:str