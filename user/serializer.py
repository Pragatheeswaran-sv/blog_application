from pydantic import BaseModel
from uuid import UUID
import uuid

class User_serializer(BaseModel):
    id : UUID = uuid.uuid4
    name : str
    email : str
    number : str
    password : str
    profile : str = 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQIf4R5qPKHPNMyAqV-FjS_OTBB8pfUV29Phg&s'

    class Config:
        from_attributes = True

class User_update_serializer(BaseModel):

    name : str | None = None
    email : str | None = None
    number : str | None = None
    password : str | None = None
    profile : str | None = None

    class Config:
        from_attributes = True