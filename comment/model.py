from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from config import *
import uuid

class Comment(Base):
    __tablename__ = 'comment'

    id = Column(UUID, primary_key= True, default= uuid.uuid4)
    post_id = Column(UUID, ForeignKey("post.id"))
    user_id = Column(UUID, ForeignKey("users.id"))
    comment = Column(String(256))
    reply_id = Column(UUID, ForeignKey("comment.id"), nullable= True)
    created_at = Column(DateTime, default = datetime.now())
    update_at = Column(DateTime, default = datetime.now(), onupdate= datetime.now())
    is_active = Column(Boolean, default = True)

    # post_id = relationship("Post", back_populates='comment_id', cascade='all, delete-orphan')
    # user_id = relationship("Users", back_populates='comment_id', cascade='all, delete-orphan')