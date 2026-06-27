import json
import random
from pydantic import BaseModel

#Models

class Item(BaseModel):
    id: int
    name: str
    category: str

class CreateItem(BaseModel):
    name: str
    category: str

#Storage functions

def load_items():
    with open("app/data/data.json", 'r') as file:
        data = json.load(file)
        items = [Item(**item) for item in data]
    return items

def save_items(items):
    with open("app/data/data.json", 'w') as file:
        json.dump([item.__dict__ for item in items], file, indent=4)

#CRUD operations

def get_items() -> list[Item]:
    return load_items()

def add_item(item: CreateItem):
    items = load_items()
    new_id = max(item.id for item in items) + 1 if items else 1
    new_item = Item(id=new_id, name=item.name.lower().strip(), category=item.category.lower().strip())
    items.append(new_item)
    save_items(items)

def remove_item(item_id: int):
    items = load_items()
    items = [item for item in items if item.id != item_id]
    save_items(items)

def roll_item(category: str) -> Item:
    items = load_items()
    if not items: return None
    category_items = [item for item in items if item.category == category.lower().strip()]
    if not category_items: return None
    return random.choice(category_items)