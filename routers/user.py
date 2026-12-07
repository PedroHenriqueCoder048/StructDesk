from fastapi import APIRouter,Depends
from typing import Annotated
from models.models import User,Departament,Position
from schemas.schemas import CreateUser
from database.config import FileDatabase

database = FileDatabase("users",User)

user = APIRouter(
    prefix="/user",
    tags=["user"])

@user.post("/",status_code=201)
async def create_user(user_schema:Annotated[CreateUser,Depends()]):

    user = User(
        id=212,
        name= user_schema.name,
        age=user_schema.age,
        departament=user_schema.departament,
        position=user_schema.position
    )

    return user_schema

@user.get("/user/",status_code=200)
def get_users():
    fake_users_db = [
        {"name": "Pedro", "departament": "TI", "position": "Analista", "age": 21},
        {"name": "Ana", "departament": "RH", "position": "Recrutadora", "age": 28},
        {"name": "Carlos", "departament": "Financeiro", "position": "Contador", "age": 35},
        {"name": "Mariana", "departament": "TI", "position": "Desenvolvedora", "age": 25},
        {"name": "Lucas", "departament": "Marketing", "position": "Designer", "age": 30},
        ]
    
    return fake_users_db

routers_called= APIRouter(
    prefix="/called",
    tags=["called"])

# @routers_called.get("/use")
# async def get_users():

#     fake_users_db = [
#     {"name": "Pedro", "departament": "TI", "position": "Analista", "age": 21},
#     {"name": "Ana", "departament": "RH", "position": "Recrutadora", "age": 28},
#     {"name": "Carlos", "departament": "Financeiro", "position": "Contador", "age": 35},
#     {"name": "Mariana", "departament": "TI", "position": "Desenvolvedora", "age": 25},
#     {"name": "Lucas", "departament": "Marketing", "position": "Designer", "age": 30},
#     ]

#     return fake_users_db

# @routers_user.get("/")
# async def create_user(user:User):
#     return 

# @routers_user.put("/")
# async def create_user(user:User):
#     return user

# @routers_user.delete("/")
# async def create_user(user:User):
#     return user

# routers_