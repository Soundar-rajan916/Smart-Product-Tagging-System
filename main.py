from fastapi import FastAPI, Query
from src.backend import backend
import json
import uvicorn

app = FastAPI(title="Product Tagger API")


@app.get("/tag")
async def tag_products(products: list[str] = Query(...)):
    query = ", ".join(products)
    result = backend(query)
    return json.loads(result)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)