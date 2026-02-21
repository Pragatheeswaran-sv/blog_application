from fastapi import FastAPI
from user.api import *
from post.api import *
from comment.api import *
from config import *

app = FastAPI(debug=True)

Base.metadata.create_all(bind=engine)

app.include_router(user_route)
app.include_router(post_route)
app.include_router(comment_route)


@app.get('/')
def get():
    return 'hello'

@app.get('/user')
def user():
    return get_users()


