#importaciones
from fastapi import FastAPI
import asyncio

#instancias del servidor
app = FastAPI()

#Endpins
@app.get("/")
async def bienvenido():
    #clave - Valor
    return {"mensaje":"Bienvenido a FastAPI"}

#uvicorn main:app --reload 

@app.get("/holaMundo")
async def Hola():
    #clave - Valor
    await asyncio.sleep(5)
    return {"mensaje":"Hola Mundo desde FastAPI",
            "status":"200 OK"
            }