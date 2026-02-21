from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from config import *
import uuid

class Post(Base):
    __tablename__ = 'post'

    id = Column(UUID, primary_key= True, default= uuid.uuid4)
    title = Column(String(256))
    desc = Column(String(50), unique= True)
    user_id = Column(UUID, ForeignKey("users.id"))
    created_at = Column(DateTime, default = datetime.now())
    update_at = Column(DateTime, default = datetime.now(), onupdate= datetime.now())
    is_active = Column(Boolean, default = True)

    # user_id = relationship("Users", back_populates='post_id', cascade='all, delete-orphan')
    # comment_id = relationship("Comment", back_populates='post_id', cascade='all, delete-orphan')