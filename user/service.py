import shutil
from .serializer import User_serializer, User_update_serializer, User_response
from .model import Users, Token
from fastapi import Depends, UploadFile, status, Response, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from config import *
from credential import *
import uuid , os, base64

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def users_list(db, token):
    try:
        token = db.query(Token).filter(Token.token == token).first()
        print(token.is_active)
        if not token.is_active:
            return Response(content = 'Token expire', status_code = status.HTTP_400_BAD_REQUEST)
        users = db.query(Users).filter_by(is_active = True).all()
        print(users)
        if len(users) > 0:
            return {
                "message": "list of users",
                "properties": users,
                "status_code" : 200
            }
        return Response(content = 'No user exists', status_code = status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)

def add_user(name, email, number, password, profile: UploadFile, db):
    try:
        existing_user = db.query(Users).filter_by(email=email, number=number).first()
        if existing_user:
            return Response(content="User already exists", status_code=status.HTTP_400_BAD_REQUEST)
        if profile:
            file_name = f"{uuid.uuid4()}.{profile.filename}"    
            file_path = os.path.join(UPLOAD_DIR, file_name)
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(profile.file, buffer)
            profile_url = file_path 
        else:
            profile_url = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQIf4R5qPKHPNMyAqV-FjS_OTBB8pfUV29Phg&s"

        new_user = Users(
            name=name,
            email=email,
            number=number,
            password=password,
            profile=profile_url
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        db.close()
       
        data = {
            'id': new_user.id,
            'name': new_user.name,
            'email': new_user.email,
            'number': new_user.number,
            'profile' : new_user.profile
        }

        return {"message": "User created successfully", "properties": data, "status_code" : 200}
    except Exception as e:
        return Response(content=str(e), status_code=status.HTTP_400_BAD_REQUEST)

def update_field(id: uuid, payload: dict, db, token):
    try:
        token = db.query(Token).filter(Token.token == token).first()
        if not token.is_active:
            return Response(content='Token expire', status_code=status.HTTP_400_BAD_REQUEST)
        user = db.query(Users).filter_by(id = id).first()
        print(user)
        if user:
            update_data = payload.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                print(key, value)
                setattr(user, key, value)
            db.commit()
            db.close()                  
            return {
                "message": "User updated successfully",
                "properties": update_data,
                "status_code" : 200
            }
        return Response(content= 'User not found', status_code = status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        print('ERROR OCCURED :',e)
        return Response(content= str(e), status_code=status.HTTP_400_BAD_REQUEST)

def remove_user(id: uuid, db, token):
    try:
        print(token)
        token = db.query(Token).filter(Token.token == token).first()
        print(token.is_active)
        if not token.is_active:
            return Response(content='Token expire', status_code=status.HTTP_400_BAD_REQUEST)
        if not id:
            return Response(content='Provide ID to delete', status_code= status.HTTP_400_BAD_REQUEST)
        
        user = db.query(Users).filter_by(id = id, is_active= True).first()
        print(user)
        if user:
            name = user.name
            user.is_active = False
            print(user.is_active)
            db.commit()
            db.close()
            return {
                'message' : 'User deleted successfully',
                'properties' : {'user_name' : name},
                'status_code': 200 
            }
        return Response(content='User not found', status_code= status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)
    

def genereate_token(data, db):
    try:
        email = data['email']
        print(email)
        data['time'] = str(datetime.now())
        user = db.query(Users).filter_by(email = email, is_active = True).first()
        if user:
            token = jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)
            new_token = Token(email = email, token = token)
            db.add(new_token)
            db.commit()
            db.refresh(new_token)
            db.close()
            return {'message': 'Token generated successfully','access token': token, 'status_code' :  status.HTTP_200_OK}
        return Response(content='User not found', status_code= status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        print('ERROR', e)
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)

def verify_token(token = Depends(oauth2_scheme),db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload['email']
        user = db.query(Users).filter_by(email = email, is_active = True).first()
        credentials_exception = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
        if user:
            return token
        raise credentials_exception 
    except Exception as e:
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)

def check_user(data):
    try:
        if data:
            return verify_token(data)
        return Response(content= 'Provide email and id to generate token', status_code = status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)

def restrict_user(db, token):
    try:
        print(token)
        token = db.query(Token).filter(Token.token == token).first()
        if token:
            token.is_active = False
            name = token.email
            
            db.commit()
            db.close()
            return {
                'message' : 'Log out successfuly',
                'properties' : {'user_name' : name},
                'status code': 200 
            }
        return token
    except Exception as e:
        return Response(content= e, status_code = status.HTTP_400_BAD_REQUEST)


