from pydantic import BaseModel
from uuid import UUID
from typing import List, Optional
import uuid

class Post_serializer(BaseModel):
    id : UUID = uuid.uuid4
    title : str
    desc : str
    user_id : UUID

    class Config:
        from_attributes = True

class Post_response_serializer(BaseModel):
    
    title : str | None = None
    desc : str | None = None
    user_id : UUID | None = None

    class Config:
        from_attributes = True

class Post_response(BaseModel):
 
    message: str 
    properties: List[Post_serializer] | None
    status_code: int

    class Config:
        from_attributes = True

class Create_post(BaseModel):
    
    title : str 
    desc : str 
    user_id : UUID 
   
    class Config:
        from_attributes = True