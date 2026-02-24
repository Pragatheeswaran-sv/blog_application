from fastapi import APIRouter, HTTPException
from .service import *
from .serializer import *
from user.service import verify_token
from sqlalchemy.orm import Session
comment_route = APIRouter(
    prefix= '/comment',
    tags= ['comment'],
    responses={404: {"description": "Not found"}}
)

@comment_route.get('/comment_list')
def get_comment(db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return comment_list(db, token)

@comment_route.post('/new_comment')
def new_comment(comment: comment_serializer, db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return add_comment(comment, db, token)

@comment_route.patch('/update_comment/{id}/')
def update_comment(id, data: comment_update_serializer, db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return update_field(id, data, db, token)

@comment_route.delete('/delete_comment/{id}/')
def delete_comment(id, db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return remove_comment(id, db, token)
