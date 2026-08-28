from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello World"}


@app.get("/object/{name}")
def get_object(name: str):
    return {"name": name}
