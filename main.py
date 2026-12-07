from fastapi import FastAPI
import asyncio
import uvicorn
from routers.user import user

app = FastAPI()

app.include_router(user)

@app.get("/")
async def root():
    return {"menssage":"Hello bigger applications"}

def main():
    uvicorn.run("main:app", host="127.0.0.1", port=8000,log_level="info")


if __name__ == "__main__":
    main()