from fastapi import FastAPI,HTTPException,Depends
from database.connect import eingin,Seesionlocal,get_db
from schema.tabls import Bass,User,User_auth,pwd_context
from sqlalchemy.orm import Session
from model.model import userResponse,Users,User_reg,User_reg_response,User_log
from pydantic import EmailStr
from model.auth import create_access_token,create_refresh_token,get_current_user

Bass.metadata.create_all(eingin)

app=FastAPI()

@app.post("/add_user",response_model=userResponse)
def add_user(user_data:Users,db:Session=Depends(get_db)):
    add_user_data=User(
        name=user_data.name,
        s_class=user_data.s_class
    )

    if add_user_data is None:
        raise  HTTPException(status_code=404,detail="User data not found")
    

    db.add(add_user_data)
    db.commit()
    db.refresh(add_user_data)

    return add_user_data

@app.get("/",response_model=list[userResponse])
def get_data(db:Session=Depends(get_db)):
    get_user=db.query(User).all()
    
    if get_user is None:
        raise HTTPException(status_code=404,detail="User not found")
    return get_user


@app.put("/update/{id}")
def updata_user(id:int,user_data:Users,db:Session=Depends(get_db)):
    update_uset_data=db.query(User).filter(User.id==id).first()

    if update_uset_data is None:
        raise HTTPException(status_code=404,detail="update data not found")
    
    update_uset_data.name=user_data.name
    update_uset_data.s_class=user_data.s_class

    db.commit()
    db.refresh(update_uset_data)

    return update_uset_data


@app.delete("/delete/{id}")
def delete_user(id:int,db:Session=Depends(get_db)):
    delet_user=db.query(User).filter(User.id==id).first()

    if delet_user is None:
        raise HTTPException(status_code=404,detail=("data note found"))
    db.delete(delet_user)
    db.commit()

    return delet_user


@app.post("/user_reg",response_model=User_reg_response)
def  user_reg(user_data:User_reg,db:Session=Depends(get_db)):

    haspassword=pwd_context.hash(
        user_data.password
    )

    user_reg_data=User_auth(
        name=user_data.name,
        email=user_data.email,
        password=haspassword
    )

    if user_reg_data is None:
        raise HTTPException(status_code=404,detail="reg data not found")
    
    db.add(user_reg_data)
    db.commit()
    db.refresh(user_reg_data)

    return user_reg_data



@app.post("/login")
def  login(user_log:User_log,db:Session=Depends(get_db)):

    user_log_db=db.query(User_auth).filter(User_auth.email==user_log.email).first()
    
    if user_log_db is None:
        raise HTTPException(status_code=404,detail="User not found")

    verify_pass=pwd_context.verify(
        user_log.password,
        user_log_db.password
    )

    if not verify_pass:
        raise HTTPException(status_code=401,detail="Wrong password")
    
    access_token=create_access_token(
        data={"sub":user_log_db.email}
    )

    refresh_token=create_refresh_token(
        data={"sub":user_log_db.email}
    )
    
    return {
        "msg":"Login successfully",
        "access_token":access_token,
        "refresh_token":refresh_token,
        "token_type":"bearer"
    }


@app.get("/user_get",response_model=list[User_reg_response])
def auth_get(db:Session=Depends(get_db)):
    user_get=db.query(User_auth).all()

    return user_get

@app.get("/profile")
def profile(
        current_user=Depends(get_current_user)
):
    

    return {
        "email":current_user
    }