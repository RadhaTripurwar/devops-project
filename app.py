from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "DevOps Project Running"}

@app.get("/hello")
def hello():
    return {"msg": "hello devops"}

@app.get("/status")
def status():
    return {"status": "running"}

@app.get("/name")
def name():
    return {"name" : "developer"}

@app.get("/surname")
def surname():
    return {"surname : tritri"}