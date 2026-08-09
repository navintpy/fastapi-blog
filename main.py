from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

posts: list[dict] = [
    {
        "id": 1,
        "author": "Corey Schafer",
        "title": "FastAPI is Awesome",
        "content": "This framework is really easy to use and super fast.",
        "date_posted": "July 28, 2026",
    },
    {
        "id": 2,
        "author": "John Doe",
        "title": "Python is Great for Web Developement",
        "content": "Python is Great for Web Developement, and FastAPI make it even better.",
        "date_posted": "July 29, 2026",
    },
]


# @app.get("/")
# def home():
#     return {"message": "Hello World!"}


# False = Disable in Swagger but Browser its working
@app.get("/", response_class=HTMLResponse, include_in_schema=False)

# False =  Disable in Swagger but On Browser its Working
@app.get("/posts", response_class=HTMLResponse, include_in_schema=False)
def home():
    return f"<h1> {posts[0]['title']} </h1>"


@app.get("/api/posts")
def get_posts():
    return posts


# @app.get("/api/posts", response_class=HTMLResponse)
# def get_posts():
#     return posts
