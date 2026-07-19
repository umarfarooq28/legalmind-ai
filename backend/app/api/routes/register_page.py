from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from passlib.context import CryptContext
from db.postgres import Session_Local,User
router6 = APIRouter()

cryptcontext = CryptContext(schemes=["bcrypt"], deprecated ="auto")

class Register(BaseModel):
    name : str
    emailId : str
    password : str
    role : str

@router6.post("/register")
def register(request : Register):
    db = Session_Local()

    existing_user = db.query(User).filter(User.email == request.emailId).first()

    if existing_user:
        HTTPException(status_code=400 , detail="email already registerted")


    hash_password = cryptcontext.hash(request.password)

    registerForm = User(
        name = request.name,
        email = request.emailId,
        hased_password = hash_password,
        role = request.role
    )
    db.add(registerForm)
    db.commit()
    db.refresh(registerForm)
    db.close()

    return {"message": "User registered successfully", "id": registerForm.id}