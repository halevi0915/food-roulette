from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

from app.storage import get_items, add_item, remove_item, roll_item, CreateItem

app = FastAPI()
app.mount("/static", StaticFiles(directory="app/static"), name="static")

#Pages

@app.get("/", response_class=HTMLResponse)
def index():
    return open("app/static/index.html").read()

@app.get("/item_list", response_class=HTMLResponse)
def item_list():
    return open("app/static/item_list.html").read()

#API Endpoints

@app.get("/items")
def get_item_list():
    items = get_items()
    return items

@app.post("/items")
def create_item(item: CreateItem):
    add_item(item)

@app.delete("/items")
def delete_item(item_id: int):
    remove_item(item_id)

@app.get("/roll")
def get_rolled_item(category: str):
    item = roll_item(category)
    if not item: raise HTTPException(status_code=404)
    return item