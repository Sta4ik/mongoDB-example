from beanie import Document
from beanie import init_beanie
import asyncio
from pymongo import AsyncMongoClient
from pydantic import BaseModel
from beanie.operators import In

class Category(BaseModel):
    name: str
    description: str

class Product(Document):
    name: str
    price: float
    category: Category

    class Settings:
        name = "products"

async def main():
    client = AsyncMongoClient("mongodb://localhost:27017")
    db = client.MyDB

    await init_beanie(database=db, document_models=[Product])

    """product = [Product(name="Bread", price=100,
                      category=Category(name="Food", description="...")),
                Product(name="Phone", price=2134,
                      category=Category(name="Electronics", description="...")),
                Product(name="Water", price=20,
                      category=Category(name="Drink", description="..."))
                      ]
    await Product.insert_many(product)"""

    laptop = await Product.find(In(Product.price, [100, 20])).to_list()
    print(laptop)

if __name__ == '__main__':
    asyncio.run(main())