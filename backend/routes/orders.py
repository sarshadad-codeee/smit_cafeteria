from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from database import connect

router = APIRouter()

class OrderRequest(BaseModel):
    item: str
    quantity: int

MENU_PRICES = {
    "Tea": 50,
    "Coffee": 150,
    "Cold Drink": 100,
    "Pakoro": 80,
    "Fruit Chat": 120,
    "Juice": 150,
    "Fruits": 200
}

@router.post("/order")
def create_order(order: OrderRequest):
    price = MENU_PRICES.get(order.item)
    if price is None:
        raise HTTPException(status_code=400, detail="Item not found on the menu")
    
    total = price * order.quantity

    conn = connect()
    try:
        cur = conn.cursor()
        cur.execute("INSERT INTO orders (item, quantity, total, date) VALUES (?, ?, ?, datetime('now'))",
                    (order.item, order.quantity, total))
        conn.commit()
    finally:
        conn.close()

    return {"total": total}
