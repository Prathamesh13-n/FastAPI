from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

posts:list[dict] = [
    {
        "id": 1 ,
        "author" :"ViperX",
        "tittle": "Learing the fastapi",
        "content" : "how to used in websites a fastapi",
        "started" : "DEC 21 2026",
      },
      {
        "id": 2,
        "author" :"ViperX",
        "tittle": "Learing the fastapis",
        "content" : "how to used in websites a fastapi",
        "started" : "DEC 22 2026",
      }
]


@app.get("/" , response_class=HTMLResponse , include_in_schema=False)
@app.get("/posts" , response_class=HTMLResponse , include_in_schema=False)
def home():
    return f"<h1>{posts[0]['tittle']}</h1>"


@app.get("/api/posts")
def get_posts():
    return posts