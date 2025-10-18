from fastapi import FastAPI
from models import Product

# Create an instance of the FastAPI class
app = FastAPI()

# Define a path operation decorator for the root URL ("/")
@app.get("/")
def read_root():
    """
    This is the root endpoint of the API.
    """
    return {"message": "Hello, World!"}

# Define another endpoint
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    """
    This endpoint retrieves an item by its ID.
    An optional query parameter 'q' can also be provided.
    """
    return {"item_id": item_id, "q": q}

# products = [
#     {"name": "Product 1", "price": 10.99, "quantity": 5},
#     {"name": "Product 2", "price": 19.99, "quantity": 10},
#     {"name": "Product 3", "price": 5.49, "quantity": 20},
#     {"name": "Product 4", "price": 7.99, "quantity": 15},
#     {"name": "Product 5", "price": 12.99, "quantity": 8},
#     {"name": "Product 6", "price": 9.99, "quantity": 12},
#     {"name": "Product 7", "price": 14.99, "quantity": 18},
#     {"name": "Product 8", "price": 6.49, "quantity": 25},
#     {"name": "Product 9", "price": 11.99, "quantity": 10},
#     {"name": "Product 10", "price": 8.99, "quantity": 15},
#     {"name": "Product 11", "price": 13.99, "quantity": 7},
#     {"name": "Product 12", "price": 16.99, "quantity": 12},
# ]

products = [
    Product(id=1, name="Product 1", description="This is the first product.", price=10.99, in_stock=True),
    Product(id=2, name="Product 2", description="This is the second product.", price=19.99, in_stock=False),
    Product(id=3, name="Product 3", description=None, price=5.49, in_stock=True),   
]

@app.get("/products")
def read_products():
    """
    This endpoint retrieves a list of products.
    """
    return {"products": products}

@app.get("/product/{product_id}")
def read_product(product_id: int):
    """
    This endpoint retrieves a specific product by its ID.
    """
    for product in products:
        if product.id == product_id:
            return {"product": product}
    return {"error": "Product not found"}