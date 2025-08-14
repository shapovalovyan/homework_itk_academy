
from service.user import UserService
from database.database import get_db_session
from sqlalchemy.orm import Session
from fastapi import Depends


def get_user_service(
        db_session: Session = Depends(get_db_session)) -> UserService:
    return UserService(db_session=db_session)