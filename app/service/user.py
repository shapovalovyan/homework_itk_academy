from dataclasses import dataclass
from fastapi import HTTPException

from sqlalchemy.orm import Session
from sqlalchemy import select



from schemas.user import UserCreateSchema, UserResponseSchema
from models import User

@dataclass
class UserService:
    
    db_session: Session


    def get_user(self, user_id) -> User | None:

        query = select(User).where(User.id == user_id)

        with self.db_session as session:
            return session.execute(query).scalar()



    def create_user(self, username: str, email: str) -> UserResponseSchema:


        with self.db_session as session:

            db_user = session.query(User).filter(User.email == email).first()
            if db_user:
                raise HTTPException(status_code=400, detail="Email already registered")
            new_user = User(name=username, email=email)
            session.add(new_user)
            session.commit()
            session.refresh(new_user)
            return new_user
        

    def get_user_all(self):


        with self.db_session as session:

            users = session.execute(select(User)).scalars().all()

            return users
    
    def read_user_one(self, user_id) -> UserResponseSchema:

        with self.db_session as session:
        
            user = session.query(User).filter(User.id == user_id).first()
            if not user:
                raise HTTPException(status_code=404, detail="User not found")
            return user
    
    def update_user(self, user_id: int, user_data: UserCreateSchema) -> UserResponseSchema:

        with self.db_session as session:
                
            user = session.query(User).filter(User.id == user_id).first()
            if not user:
                raise HTTPException(status_code=404, detail="User not found")
            user.name = user_data.name
            user.email = user_data.email
            session.commit()
            session.refresh(user)
            return self.get_user(user.id)
    
    def delete_user(self, user_id):
        
        with self.db_session as session:

            user = session.query(User).filter(User.id == user_id).first()
            if not user:
                raise HTTPException(status_code=404, detail="User not found")
            session.delete(user)
            session.commit()
            return {"message": "User deleted"}
