from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from config import *
import uuid


class Users(Base):
    __tablename__ = 'users'

    id = Column(UUID, primary_key= True, default= uuid.uuid4)
    name = Column(String(256))
    email = Column(String(50), unique= True)
    number = Column(String(10), unique= True)
    password = Column(String(8), nullable = False)
    profile = Column(String(256), default='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQIf4R5qPKHPNMyAqV-FjS_OTBB8pfUV29Phg&s')
    created_at = Column(DateTime, default = datetime.now())
    update_at = Column(DateTime, default = datetime.now(), onupdate= datetime.now())
    is_active = Column(Boolean, default = True)

    # post_id = relationship("Post", back_populates='user_id', cascade='all, delete-orphan')
    # comment_id = relationship("Comment", back_populates='user_id', cascade='all,  delete-orphan')
    # token_id = relationship("Token", back_populates='user_id', cascade='all,  delete-orphan')


class Token(Base):
    __tablename__ = 'tokens'

    id = Column(UUID, primary_key= True, default= uuid.uuid4)
    email = Column(String(50))
    token = Column(String(256))
    log_in = Column(DateTime, default = datetime.now())
    log_ou = Column(DateTime, default = datetime.now(), onupdate= datetime.now())
    is_active = Column(Boolean, default = True)

    # user_id = relationship("User", back_populates='token_id', cascade='all,  delete-orphan')