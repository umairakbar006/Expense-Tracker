from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from app import schemas, database, models, security

router = APIRouter(prefix= '/users')

@router.post("/create", response_model= schemas.UserOut, status_code= status.HTTP_201_CREATED)
def create_users(user: schemas.UserCreate, db: Session= Depends(database.get_db)):
    existing = db.query(models.User).filter(models.User.email==user.email).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail= f'User with this email already found')
    new_user = models.User(email= user.email, hashed_password = security.hash_password(user.password))
    db.add (new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
