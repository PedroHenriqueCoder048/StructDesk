from enum import Enum
from pydantic import BaseModel

class Departament(str, Enum):
    TI = "TI"
    RH = "RH"
    FINANCEIRO = "Financeiro"

class Position(str, Enum):
    ESTAGIARIO = "Estagiário"
    ANALISTA = "Analista"
    SUPERVISOR = "Supervisor"
    GERENTE = "Gerente"
    DIRETOR = "Diretor"

class CreateUser(BaseModel):
    name: str
    departament: Departament
    position: Position
    age: int