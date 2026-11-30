from fastapi import FastAPI
from fastapi.responses import JSONResponse
from database import Base, engine
from routes import router
from service import ProductNotFoundError, InvalidProductError
import models
 
Base.metadata.create_all(bind=engine)
app = FastAPI(title="CommerceHub FastAPI")
app.include_router(router)
 
@app.get("/")
def home():
    return {"framework": "FastAPI"}
 
@app.exception_handler(ProductNotFoundError)
async def not_found_handler(request, exc):
    return JSONResponse(status_code=404, content={"detail": str(exc)})
 
@app.exception_handler(InvalidProductError)
async def invalid_product_handler(request, exc):
    return JSONResponse(status_code=422, content={"detail": str(exc)})

