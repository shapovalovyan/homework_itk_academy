
from typing import Annotated

from fastapi import APIRouter, Depends


from schemas.user import UserResponseSchema, UserCreateSchema
from service.user import UserService
from dependecy import get_user_service



router = APIRouter(prefix='/user', tags=['User'])



# CREATE – Добавление пользователя
@router.post(
        "/",
        response_model=UserResponseSchema)
def create_user(
    body: UserCreateSchema,
    user_service: Annotated[UserService, Depends(get_user_service)]
) -> UserResponseSchema:
    
    return user_service.create_user(username=body.name, email=body.email)


# READ (ALL) – Получение всех пользователей
@router.get(
        "/all", 
        response_model=list[UserResponseSchema])
def read_users(
    user_service: Annotated[UserService, Depends(get_user_service)]
    ) -> UserResponseSchema:
    return user_service.get_user_all()


# READ (ONE) – Получение пользователя по ID
@router.get(
        "/one/{user_id}",
        response_model=UserResponseSchema)
def read_user_one(
    user_id: int,
    user_service: Annotated[UserService, Depends(get_user_service)]
    ) ->UserResponseSchema:

    return user_service.read_user_one(user_id=user_id)

    


# UPDATE – Обновление данных пользователя
@router.put(
        "/{user_id}",
        response_model=UserResponseSchema)
def update_user(
    user_id: int,
    user_data: UserCreateSchema, 
    user_service: Annotated[UserService, Depends(get_user_service)]
    ) -> UserResponseSchema:

    return user_service.update_user(user_id, user_data)


# DELETE – Удаление пользователя
@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    user_service: Annotated[UserService, Depends(get_user_service)]):
    
    return user_service.delete_user(user_id=user_id)
