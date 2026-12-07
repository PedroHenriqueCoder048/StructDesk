from pydantic import BaseModel
from enum import Enum

class CreateUser(BaseModel):
    name:str
    departament: Departament
    position:Position
    age: int 

class Departament(str,Enum):
    TI = "TI"
    RH = "RH"
    FINANCEIRO = "Financeiro"

class Position(str):
    ESTAGIARIO ="Estagiário"
    ANALISA="Analista"
    SUPERVIDOR = "Supervisor"
    GERENTE="Gerente"
    DIRETOR= "Diretor"