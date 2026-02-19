from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

#crfar un objeto que represente mi aplicacion

app = FastAPI()

#Configurar solicitudes cross-origin

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credential=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/getjson")

def getJSON(localidad:int):
    #conectarse a la API del jardin botanico
    if localidad==1:
        nombre="P"
    elif localidad==2:
        nombre="C"
    elif localidad==3:
        nombre="Co"

    return {llamarAPI}

#@app.get('/')

#def saludar():
#    saludo = {
#        "mensaje": "Hola mundo"
#}

#    return saludo

#@app.get('/despedir')

#def despedirse():
#    mensaje = {
#        "mensaje": "Adios mundo"
#    }
#    return mensaje