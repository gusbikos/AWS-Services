from typing import Union
from fastapi.middleware.cors import CORSMiddleware


from fastapi import FastAPI

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

cars = [
    {"id": 1, "model": "Nissan", "make": "Sentra", "year": 2010},
    {"id": 2, "model": "Toyota", "make": "Supra", "year": 2015},
    {"id": 3, "model": "Chevrolet", "make": "Tahoe" ,"year": 2020},
    {"id": 4, "model": "Jeep", "make": "Wrangler", "year": 2026},
    {"id": 5, "model": "Fiat", "make": "Mini", "year": 1999},
    {"id": 6, "model": "Smart car", "make": "clowns", "year": 2001},
]

@app.get("/cars")
def get_cars():
    return cars

@app.get("/car/{car_id}")
def get_single_car(car_id: int):
    for car in cars:
        if car["id"] == car_id:
            return car
    return None





































































# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# items = [
#     {"id": 1, "name": "Apple"},
#     {"id": 2, "name": "Banana"},
#     {"id": 3, "name": "Orange"},
#     {"id": 4, "name": "Kiwi"},
#     {"id": 5, "name": "Lime"},
# ]

# @app.get("/items")
# def get_items():
#     return items


# @app.get("/item/{item_id}")
# def get_item(item_id: int):
#     for item in items:
#         if item["id"] == item_id:
#             return item
#     return None