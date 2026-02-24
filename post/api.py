from fastapi import APIRouter
from user.service import verify_token
from .service import *
from .serializer import *

post_route = APIRouter(
    prefix= '/post',
    tags= ['post'],
    responses={404: {"description": "Not"}}
)

@post_route.get('/post_list', response_model= Post_response)
def get_post(db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return post_list(db, token)

@post_route.post('/upload_post')
def upload_post(post: Post_serializer, db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return add_post(post, db, token)

@post_route.patch('/update_post/{id}/')
def update_user(id, data: Post_response_serializer, db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return update_field(id, data, db, token)

@post_route.delete('/delete_post/{id}/')
def delete_post(id, db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return remove_post(id, db, token)