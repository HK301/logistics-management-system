#This is Hari Krishna First FastAPI Application
from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def home():
    return {'message':'Logistics application is started'}

