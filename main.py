from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn


app= FastAPI()

#ej1 hacer un hello world
@app.get("/")
def root():
    return{"mensaje":"Hola Mundo"}

#ej2 aprender a usar Pydantic (usado para validación de datos)

#creamos una clase para poder validar los datos correctamente
class ReproductorMusica(BaseModel):
    cancion: str
    artista: str
    duracion: int #duracion en segundos


try:
    pista1= ReproductorMusica(cancion = "Walk in the park", artista="Feng", duracion=194)
    print("objeto "+pista1+" cancion :"+pista1.cancion)
    data_error={"cancion": "Emotional Jerk", "artista": "Oopsy", "duracion": "200"}#dara error porque he pasado el tiempo como un string

    pista2 = ReproductorMusica(**data_error)
    print(pista2)
except Exception as e:
    print("error: "+e)
