from fastapi import APIRouter, HTTPException, Form, File, UploadFile
from .service import *
from .serializer import *
from config import *


user_route = APIRouter(
    prefix= '/user',
    tags= ['user'],
    responses={404: {"description": "Not found"}}
)

@user_route.post('/token')
def access_token(data: dict, db: Session = Depends(get_db)):
    return genereate_token(data, db)

@user_route.delete('/logout')
def logout(db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return restrict_user(db, token )

@user_route.get('/user_list', response_model= User_response)
def get_users(db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return users_list(db, token)

@user_route.post("/new_user")
def new_user(
    name: str = Form(...),
    email: str = Form(...),
    number: str = Form(...),
    password: str = Form(...),
    profile: UploadFile = File(None),  
    db: Session = Depends(get_db)
):
    return add_user(name, email, number, password, profile, db)


@user_route.patch('/update_user/{id}/')
def update_user(id, data: User_update_serializer, db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return update_field(id, data, db, token)

@user_route.delete('/delete_user/{id}/')
def delete_user(id, db: Session = Depends(get_db), token: str = Depends(verify_token)):
    return remove_user(id, db, token)


