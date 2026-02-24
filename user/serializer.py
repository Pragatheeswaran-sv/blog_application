from pydantic import BaseModel, Field
from uuid import UUID
from typing import List
import uuid

class User_serializer(BaseModel):
    id : UUID = uuid.uuid4
    name : str
    email : str
    number : str
    password : str = Field(exclude=True)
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

class User_response(BaseModel):
 
    message: str
    properties: List[User_serializer] 
    status_code: int

    class Config:
        from_attributes = True
