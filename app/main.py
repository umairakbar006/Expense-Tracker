from fastapi import Depends, FastAPI
from sqlalchemy import text
from app.database import get_db
from sqlalchemy.orm import Session
from app.routers import users, auth

app = FastAPI (title = 'Expense Tracker API')
app.include_router(users.router)
app.include_router(auth.router)

@app.get ("/health")
def health (db: Session = Depends(get_db)):
    db.execute(text('SELECT 1'))
    return {'data': 'connected'}