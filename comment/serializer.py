from pydantic import BaseModel
from uuid import UUID
import uuid
from typing import Optional

class comment_serializer(BaseModel):
    
    id : UUID = uuid.uuid4()
    post_id : UUID 
    user_id : UUID
    comment : str
    reply_id : Optional[UUID] = None
    
    class Config:
        from_attributes = True

class comment_update_serializer(BaseModel):

    post_id : UUID  | None =None
    user_id : UUID  | None =None
    comment : str  | None =None
    reply_id : UUID | None =None

    class Config:
        from_attributes = True


class comment_serializer_response(comment_serializer):
    pass

    class Config:
        from_attributes = True