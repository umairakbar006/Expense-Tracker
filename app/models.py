from app.database import Base
from sqlalchemy import Column, String, Integer, ForeignKey, Date, Numeric
from sqlalchemy import DateTime, func


class User (Base):
    __tablename__ = 'users'
    id = Column (Integer, primary_key= True)
    email = Column (String, nullable= False, unique=True)
    hashed_password = Column (String, nullable= False)
    created_at = Column (DateTime(timezone= True), server_default= func.now(), nullable= False)



class category(Base):
    __tablename__ = 'categories'
    id = Column (Integer, primary_key= True)
    name = Column (String, nullable= False)
    user_id = Column (Integer, ForeignKey("users.id"), nullable= False)

class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True)
    amount = Column(Numeric(10, 2), nullable=False)
    description = Column(String)
    spent_on = Column(Date, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)