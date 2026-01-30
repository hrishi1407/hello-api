
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, API!"}

@app.get("/square/{num}")
def square(num: int):
    return {"number": num, "square": num * num}
