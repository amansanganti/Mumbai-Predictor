from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Mumbai Rush AI Backend Running"}