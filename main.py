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
    print("objeto "+str(pista1)+" cancion :"+pista1.cancion)
    data_error={"cancion": "Emotional Jerk", "artista": "Oopsy", "duracion": "doscientos"}#dara error porque he pasado el tiempo como un string

    pista2 = ReproductorMusica(**data_error)
    print(str(pista2))
except Exception as e:
    print("error: "+str(e))

#ej3. crear una nueva ruta que permita a un usuario enviar un objeto JSON
# y que tu API lo reciba, lo valide y devuelva una respuesta.El objetivo  principal de este ejercicio es crear una nueva ruta (POST)
# que permita a un usuario enviar un objeto JSON (un alimento)  y que tu API lo reciba, lo valide y devuelva una respuesta.

class Cancion(BaseModel):
    cancion :str


@app.post("/subirCancion")
def descargarCancion(cancionPasada :str):
    try:
        descarga1=Cancion(cancion=cancionPasada)
        return {"mensaje":"cancion descargada correctamente"}

    except Exception as e:
        print("Error, la cancion que quieras descargar debe de ser un string, "+e)


#ej4. almacenar y mostrar objetos en memoria con .get los objetos se podran mostrar por ID


