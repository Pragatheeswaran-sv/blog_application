from .serializer import Post_serializer
from .model import Post
from user.model import Token
from fastapi import FastAPI, Depends, status,Response
from sqlalchemy.orm import Session
from config import *
import uuid

def post_list(db, token):
    try:
        print(token)
        token = db.query(Token).filter(Token.token == token).first()
        print(token.is_active)
        if not token.is_active:
            return 'Token expire'
        
        posts = db.query(Post).all()
        print(posts)
        if len(posts) == 0:
            return 'No post found', status.HTTP_400_BAD_REQUEST
        return {
            "message": "post list",
            "properties": posts,
            "status code" : 200
        }
    except Exception as e:
        print(e)

def add_post(post, db, token):
    try:
        print(token)
        token = db.query(Token).filter(Token.token == token).first()
        print(token.is_active)
        if not token.is_active:
            return 'Token expire'
        print(post)
        if post:
            new_post = Post(title = post.title, desc = post.desc, user_id = post.user_id)
            db.add(new_post)
            db.commit()
            db.refresh(new_post)
            db.close()
            return {
                "message": "Post Uploaded successfully",
                "data": new_post,
                'status code' : 200
            }
        return Response(content= 'Upload post', status_code = status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return {'message' : e, 'status code': 400}
    

def update_field(id: uuid, payload: dict, db, token):
    print(id)
    try: 
        print(token)
        token = db.query(Token).filter(Token.token == token).first()
        print(token.is_active)
        if not token.is_active:
            return 'Token expire'
        post = db.query(Post).filter_by(id = id).first()
        print(post)
        if post:
            update_data = payload.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                print(key, value)
                setattr(post, key, value)
            db.commit()
            db.close()                  
            return {
                "message": "Post updated successfully",
                "properties": update_data,
                "status code" : 200
            }
        return Response(content= 'Post not found', status_code = status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        print('ERROR OCCURED :',e)
        return f'ERROR OCCURED : {e}', 400


def remove_post(id: uuid, db, token):
    try:
        print(token)
        token = db.query(Token).filter(Token.token == token).first()
        print(token.is_active)
        if not token.is_active:
            return 'Token expire'
        if not id:
            return Response(content='Provide ID to delete', status_code= status.HTTP_400_BAD_REQUEST)
        
        post = db.query(Post).filter_by(id = id, is_active= True).first()
        print(post)
        if post:
            name = post.title
            post.is_active = False
            print(post.is_active)
            db.commit()
            db.close()
            return {
                'message' : 'Post deleted successfully',
                'properties' : {'staff_name' : name},
                'status code': 200 
            }
        return Response(content='Post not found', status_code= status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)
    
