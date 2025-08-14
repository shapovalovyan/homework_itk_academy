from pydantic import BaseModel

class UserCreateSchema(BaseModel):
    name: str | None = None
    email: str | None = None


class UserResponseSchema(BaseModel):
    id: int | None = None
    name: str | None = None
    email: str | None = None

    class Config:
        from_attributes = True  
