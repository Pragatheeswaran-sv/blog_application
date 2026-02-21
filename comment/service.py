from .serializer import comment_serializer, comment_update_serializer
from .model import Comment
from user.model import Token
from fastapi import Depends, status,Response
from sqlalchemy.orm import Session
from sqlalchemy.orm import aliased
from config import *
import uuid




def comment_list(db, token):
    try:
        token_obj = db.query(Token).filter(Token.token == token).first()
        if not token_obj or not token_obj.is_active:
            return 'Token expired'
        parent_comment = aliased(Comment)
        comments = db.query(Comment, parent_comment).outerjoin(
            parent_comment, Comment.reply_id == parent_comment.id
        ).all()
        comment_map = {}
        for reply, parent in comments:
            data = comment_serializer.from_orm(reply).dict()
            data["replies"] = [] 
            comment_map[str(reply.id)] = data
        root_comments = []
        for reply, parent in comments:
            if parent:
                parent_id = str(parent.id)
                if parent_id in comment_map:
                    comment_map[parent_id]["replies"].append(comment_map[str(reply.id)])
            else:
                root_comments.append(comment_map[str(reply.id)])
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
            return 'Token expire'
        print(comment)
        if comment:
            new_comment = Comment(**comment.dict())
            print(new_comment)
            db.add(new_comment)
            db.commit()
            db.refresh(new_comment)
            db.close()
            return {
                "message": "comment added successfully",
                "data": new_comment,
                'status code' : 200
            }
        return Response(content= 'comment already exists', status_code = status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)
    
def update_field(id: uuid, payload: dict,db, token):
    try:
        print(token)
        token = db.query(Token).filter(Token.token == token).first()
        print(token.is_active)
        if not token.is_active:
            return 'Token expire'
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
        return f'ERROR OCCURED : {e}', 400

def remove_comment(id: uuid, db, token):
    try:
        print(token)
        token = db.query(Token).filter(Token.token == token).first()
        print(token.is_active)
        if not token.is_active:
            return 'Token expire'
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


# def build_comment_tree(comments):
#     comment_map = {c.id: c for c in comments}
#     root_comments = []
 
#     for comment in comments:
#         if comment.self_id:
#             parent = comment_map.get(comment.self_id)
#             if parent:
#                 parent.replies.append(comment)
#         else:
#             root_comments.append(comment)
 
#     return root_comments
 
# comments = db.query(Comment).filter(
#     Comment.post_id == post_id,
#     Comment.is_active == True
# ).all()
 
# nested_comments = build_comment_tree(comments)