import uvicorn
from fastapi import FastAPI
from base import Base, engine
import models
from books import router as books_router
from loans import router as loans_router


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bibliothekssoftware", description="Bibliothekssoftware", version="1.0.0")

app.include_router(books_router)
app.include_router(loans_router)
@app.get("/")
def root():
    return {"message:" "Hello to my World\n Books / docs für die Swagger-UI"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=1024)
