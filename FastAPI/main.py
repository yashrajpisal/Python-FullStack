from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

    
class Address(BaseModel):
    city:str
    pincode:int
    
class StdInfo(BaseModel):
    name:str
    age:int
    dep:str
    address:Address


@app.get("/")
def home():
    return {"Message":"First FastAPI code"}

@app.get("/about")
def about():
    return {"Message": "This is about us page"}

# @app.get("/users/{user_id}")
# def get_users(user_id:int):
#     return {
#         "user_id": user_id
#     }


@app.get("/users/")
def get_users(user_id:int = 100):
    return {
        "user_id": user_id
    }

@app.post("/student_info")
def student_Info(info:StdInfo):
    return {
        "Student data":info
    }
