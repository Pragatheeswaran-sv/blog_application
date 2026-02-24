from .serializer import Post_serializer
from .model import Post
from user.model import Token
from fastapi import Depends, status, Response, HTTPException
from sqlalchemy.orm import Session
from config import *
import uuid

def post_list(db, token):
    try:
        token = db.query(Token).filter(Token.token == token).first()
        if not token.is_active:
            return Response(content = 'Token expire', status_code = status.HTTP_400_BAD_REQUEST)
           
        posts = db.query(Post).all()
        print(posts)
        if len(posts) <= 0:
            return Response(content = 'No post exists', status_code = status.HTTP_400_BAD_REQUEST)
        return {
            "message": "list of posts",
            "properties": posts,
            "status_code" : 200
        }
    except Exception as e:
        print(e)
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)

def add_post(post, db, token):
    try:
        token = db.query(Token).filter(Token.token == token).first()
        if not token.is_active:
            return Response(content = 'Token expire', status_code = status.HTTP_400_BAD_REQUEST)
        print(post)
        if post:
            new_post = Post(title = post.title, desc = post.desc, user_id = post.user_id)
            db.add(new_post)
            db.commit()
            db.refresh(new_post)
            db.close()
            print(new_post)
            data = {
                'id' : new_post.id,
                'title' : new_post.title,
                'description' : new_post.desc,
                'user_id' : new_post.user_id,
            }
            return {"message": "Post Uploaded successfully", "properties": data, 'status_code' : 200}
        return Response(content= 'Provide Details to Upload post', status_code = status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)
    
def update_field(id: uuid, payload: dict, db, token):
    try: 

        token = db.query(Token).filter(Token.token == token).first()

        if not token.is_active:
            return Response(content = 'Token expire', status_code = status.HTTP_400_BAD_REQUEST)
        post = db.query(Post).filter_by(id = id).first()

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
                "status_code" : 200
            }
        return Response(content= 'Post not found', status_code = status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        print('ERROR OCCURED :',e)
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)


def remove_post(id: uuid, db, token):
    try:
        print(token)
        token = db.query(Token).filter(Token.token == token).first()
        print(token.is_active)
        if not token.is_active:
            return Response(content = 'Token expire', status_code = status.HTTP_400_BAD_REQUEST)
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
                'properties' : {'post_name' : name},
                'status_code': 200 
            }
        return Response(content='Post not found', status_code= status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)
    
