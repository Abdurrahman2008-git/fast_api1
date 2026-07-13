from jose import jwt,JWTError
import secrets
from datetime import timedelta,datetime
from fastapi import HTTPException,Depends
from fastapi.security import OAuth2PasswordBearer

outh2_schema = OAuth2PasswordBearer(tokenUrl="login")

My_secrect_key=secrets.token_hex(32)
Alogorthom="HS256"

def create_access_token(data:dict):

    to_encode=data.copy()

    expire=datetime.utcnow()+timedelta(minutes=30)

    to_encode.update({"exp":expire,"type":"access"})

    creat_token=jwt.encode(
        to_encode,
        My_secrect_key,
        algorithm=Alogorthom
    )

    return creat_token


#refresh key
def create_refresh_token(data:dict):

    to_encode=data.copy()

    expire=datetime.utcnow()+timedelta(days=15)

    to_encode.update({"exp":expire,"type":"refresh"})

    creat_token=jwt.encode(
        to_encode,
        My_secrect_key,
        algorithm=Alogorthom
    )

    return creat_token


def  verify_token(token:str):
    try:
        payload=jwt.decode(
            token,
            My_secrect_key,
            algorithms=[Alogorthom]
        )

        token_type= payload.get("type")

        email= payload.get("sub")

        if email is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid tokenn"
            )
        
        if token_type =="refresh":
            raise HTTPException(
                status_code=401,
                detail="Access token is require"
            )
        
        return email
    
    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expire token"
        )

def get_current_user(
        token:str =Depends(outh2_schema)
):
    email =verify_token(token)

    return email
