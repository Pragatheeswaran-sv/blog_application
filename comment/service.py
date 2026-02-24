from .serializer import comment_serializer
from .model import Comment
from user.model import Token
from fastapi import Depends, status,Response

from sqlalchemy.orm import aliased
from config import *
import uuid


def comment_list(db, token):
    try:
        token_obj = db.query(Token).filter(Token.token == token).first()
        if not token_obj or not token_obj.is_active:
            return Response(content='Token expire', status_code=status.HTTP_400_BAD_REQUEST)
        
        parent_comment = aliased(Comment)
        comments = db.query(Comment, parent_comment).outerjoin(
            parent_comment, Comment.reply_id == parent_comment.id
        ).all()

        comment_data = {}
        root_comments = []
        for reply, parent in comments:
            data = comment_serializer.from_orm(reply).dict()
            data["replies"] = [] 
            comment_data[str(reply.id)] = data
            print('data=>',comment_data)
        
        for reply, parent in comments:
            if parent:
                parent_id = str(parent.id)
                if parent_id in comment_data:
                    comment_data[parent_id]["replies"].append(comment_data[str(reply.id)])
            else:
                root_comments.append(comment_data[str(reply.id)])
        return {
                "message": "comment list",
                "data": root_comments,
                'status code' : 200
            }

    except Exception as e:
        return Response(content=str(e), status_code=status.HTTP_400_BAD_REQUEST)
    
def add_comment(comment, db,token):
    try:
        print(token)
        token = db.query(Token).filter(Token.token == token).first()
        print(token.is_active)
        if not token.is_active:
            return Response(content='Token expire', status_code=status.HTTP_400_BAD_REQUEST)
        print(comment)
        if comment:
            new_comment = Comment(**comment.dict())
            print(new_comment)
            db.add(new_comment)
            db.commit()
            db.refresh(new_comment)
            db.close()

            data = {
                'id' : new_comment.id,
                'post_id' : new_comment.post_id,
                'user_id' : new_comment.user_id,
                'comment' : new_comment.comment,
                'reply_id' : new_comment.reply_id,
            }
            return {"message": "comment added successfully", "data": data, 'status code' : 200}
        return Response(content= 'comment already exists', status_code = status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)
    
def update_field(id: uuid, payload: dict,db, token):
    try:
        print(token)
        token = db.query(Token).filter(Token.token == token).first()
        print(token.is_active)
        if not token.is_active:
            return Response(content='Token expire', status_code=status.HTTP_400_BAD_REQUEST)
        comment = db.query(Comment).filter_by(id = id).first()
        print(comment)
        if comment:
            update_data = payload.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                print(key, value)
                setattr(comment, key, value)
            db.commit()
            db.close()                  
            return {
                "message": "comment updated successfully",
                "properties": update_data,
                "status code" : 200
            }
        return Response(content= 'comment not found', status_code = status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        print('ERROR OCCURED :',e)
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)

def remove_comment(id: uuid, db, token):
    try:
        print(token)
        token = db.query(Token).filter(Token.token == token).first()
        print(token.is_active)
        if not token.is_active:
             return Response(content='Token expire', status_code=status.HTTP_400_BAD_REQUEST)
        if not id:
            return Response(content='Provide ID to delete', status_code= status.HTTP_400_BAD_REQUEST)
        
        comment = db.query(Comment).filter_by(id = id, is_active= True).first()
        print(comment)
        if comment:
            name = comment.comment
            comment.is_active = False
            print(comment.is_active)
            db.commit()
            db.close()
            return {
                'message' : 'comment deleted successfully',
                'properties' : {'staff_name' : name},
                'status code': 200 
            }
        return Response(content='comment not found', status_code= status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)
