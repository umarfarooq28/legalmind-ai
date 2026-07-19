from fastapi import APIRouter, HTTPException,Depends
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
import os
from dotenv import load_dotenv

load_dotenv()

rounter8 = APIRouter()

OAthu2Schema = OAuth2PasswordBearer(tokenUrl="/login")

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")



def get_current_user(token : str = Depends(OAthu2Schema)):
    try:
        print(f"SECRET_KEY: {SECRET_KEY}")
        print(f"ALGORITHM: {ALGORITHM}")
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401 , detail="Invalid token")



@rounter8.get("/protected")
def protected_route(current_user : dict = Depends(get_current_user)):
    return {"message": f"Hello {current_user['email']}, your role is {current_user['role']}"}
