from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from db.postgres import Session_Local, User
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv()

route7 = APIRouter()

cryptContext =  CryptContext(schemes=["bcrypt"], deprecated = "auto")


SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
TOKEN_EXPIRE_MINUTES = os.getenv("TOKEN_EXPIRE_MINUTES")

class Loginpage(BaseModel):
    emailId : str
    password : str



@route7.post("/login")
def loginPage(request : Loginpage):

    email = request.emailId
    password = request.password

    db = Session_Local()

    user = db.query(User).filter(User.email == email).first()
    db.close()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    password_is_correct = cryptContext.verify(password,user.hased_password)

    if not password_is_correct:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    payload = {
    "sub": str(user.id),      # sub = subject = who this token belongs to
    "email": user.email,
    "role": user.role,
    "exp": datetime.utcnow() + timedelta(minutes=int(TOKEN_EXPIRE_MINUTES))
    # exp = expiry — token stops working after 60 minutes
    }
    print(f"TOKEN_EXPIRE_MINUTES value: {TOKEN_EXPIRE_MINUTES}")
    print(f"Current UTC time: {datetime.utcnow()}")
    print(f"Token expiry: {datetime.utcnow() + timedelta(minutes=int(TOKEN_EXPIRE_MINUTES))}")


    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    return {
        "access_token": token,
        "token_type": "bearer"
    
}






