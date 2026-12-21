# Task: Build a REST API Using FastAPI with GET Endpoints
# to Display a Welcome Message, Local Server Metrics, and Personal Information

from fastapi import FastAPI
from system_info import full_system_info

app = FastAPI(title="My 1st API as DevOps Engineer, Name: Chandra Shekar Nalubola")

@app.get("/hello")
def hello():
    return {"message": "This is my 1st API"}

@app.get("/metrics")
def metrics():
    return full_system_info()

@app.get("/info")
def my_info():
    return {"message": "My Name is Chandra Shekar Nalubola"}
