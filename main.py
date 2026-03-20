from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# ---------------- DATA ---------------- #
products = []
cart = []
orders = []

# ---------------- MODEL ---------------- #
class Product(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool

# ---------------- HELPER ---------------- #
def calculate_total():
    total = 0
    for item in cart:
        total += item["price"] * item["quantity"]
    return total

# ---------------- HOME ---------------- #
@app.get("/")
def home():
    return {"message": "Food Delivery API is running"}

# ================= PRODUCTS ================= #

# 1. Get all products
@app.get("/products")
def get_products():
    return products

# 2. Add product
@app.post("/products")
def add_product(product: Product):
    products.append(product.dict())
    return {"message": "Product added"}

# 3. Search
@app.get("/products/search")
def search_products(name: str = ""):
    return [p for p in products if name.lower() in p["name"].lower()]

# 4. Sort
@app.get("/products/sort")
def sort_products():
    return sorted(products, key=lambda x: x["price"])

# 5. Pagination
@app.get("/products/pagination")
def paginate(page: int = 1, limit: int = 5):
    start = (page - 1) * limit
    end = start + limit
    return products[start:end]

# 6. In-stock
@app.get("/products/in-stock")
def in_stock():
    return [p for p in products if p["in_stock"]]

# 7. Out-of-stock
@app.get("/products/out-of-stock")
def out_of_stock():
    return [p for p in products if not p["in_stock"]]

# 8. Get product by ID (KEEP THIS LAST)
@app.get("/products/{id}")
def get_product(id: int):
    for p in products:
        if p["id"] == id:
            return p
    return {"error": "Product not found"}

# 9. Update product
@app.put("/products/{id}")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i]["id"] == id:
            products[i] = product.dict()
            return {"message": "Product updated"}
    return {"error": "Product not found"}

# 10. Delete product
@app.delete("/products/{id}")
def delete_product(id: int):
    for p in products:
        if p["id"] == id:
            products.remove(p)
            return {"message": "Product deleted"}
    return {"error": "Product not found"}

# ================= CART ================= #

# 11. Add to cart
@app.post("/cart/add")
def add_to_cart(product_id: int, quantity: int):
    for p in products:
        if p["id"] == product_id:
            cart.append({
                "id": product_id,
                "name": p["name"],
                "price": p["price"],
                "quantity": quantity
            })
            return {"message": "Item added to cart"}
    return {"error": "Product not found"}

# 12. View cart
@app.get("/cart")
def view_cart():
    return cart

# 13. Update cart
@app.put("/cart/update/{product_id}")
def update_cart(product_id: int, quantity: int):
    for item in cart:
        if item["id"] == product_id:
            item["quantity"] = quantity
            return {"message": "Cart updated"}
    return {"error": "Item not found"}

# 14. Remove item
@app.delete("/cart/remove/{product_id}")
def remove_item(product_id: int):
    for item in cart:
        if item["id"] == product_id:
            cart.remove(item)
            return {"message": "Item removed"}
    return {"error": "Item not found"}

# 15. Clear cart
@app.delete("/cart/clear")
def clear_cart():
    cart.clear()
    return {"message": "Cart cleared"}

# 16. Cart total
@app.get("/cart/total")
def cart_total():
    return {"total_price": calculate_total()}

# ================= ORDERS ================= #

# 17. Checkout
@app.post("/order/checkout")
def checkout():
    if len(cart) == 0:
        return {"message": "Cart is empty"}

    total = calculate_total()

    order = {
        "id": len(orders) + 1,
        "items": cart.copy(),
        "total_price": total
    }

    orders.append(order)
    cart.clear()

    return {"message": "Order placed", "order": order}

# 18. Get all orders
@app.get("/orders")
def get_orders():
    return orders

# 19. Total revenue (WRITE BEFORE {order_id})
@app.get("/orders/total-revenue")
def total_revenue():
    total = 0
    for order in orders:
        total += order["total_price"]
    return {"total_revenue": total}

#  20. Get order by ID 
@app.get("/orders/{order_id}")
def get_order(order_id: int):
    for order in orders:
        if order["id"] == order_id:
            return order
    return {"error": "Order not found"}