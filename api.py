import secrets
import string

from fastapi.responses import RedirectResponse
from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl
from fastapi import HTTPException
from database import initialize_database, save_link, get_link

app = FastAPI()
initialize_database()

class LinkCreate(BaseModel):
    url: HttpUrl


def generate_code(length=6):
    characters = string.ascii_letters + string.digits
    code = ""

    for _ in range(length):
        code += secrets.choice(characters)

    return code


def create_link(url):
    code = generate_code()

    while get_link(code) is not None:
        code = generate_code()

    save_link(code,url)
    return code


@app.get("/")
def home():
    return {"message": "Welcome to ShortLink"}


@app.get("/status")
def check_status():
    return {"status": "running"}


@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello {name}"}


@app.post("/links")
def create_short_link(link: LinkCreate):
    code = create_link(str(link.url))
    return {"short_code": code}

@app.get("/links/{code}")
def get_short_link(code: str):
    original_url = get_link(code)

    if original_url is not None:
        return {"url": original_url}
    else:
        raise HTTPException(
            status_code=404,
            detail="Link not found"
        )


@app.get("/r/{code}")
def redirect_link(code: str):
    original_url = get_link(code)

    if original_url is not None:
        return RedirectResponse(
            url=original_url,
            status_code=307
        )

    else:
        raise HTTPException(
            status_code=404,
            detail="Link not found"
        )

