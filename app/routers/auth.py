from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import schemas, database, models, security
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter (prefix= "/Auth")

@router.post("/login", response_model= schemas.Token)
def login (form: OAuth2PasswordRequestForm= Depends(), db: Session= Depends(database.get_db)):
    user = db.query(models.User).filter(models.User.email == form.username).first()
    if not user:
        raise HTTPException(status_code= status.HTTP_401_UNAUTHORIZED, detail= f"Invalid email or password")
    token = security.create_access_token(user.id)
    return {"access_token": token, "token_type": "bearer"}
    
