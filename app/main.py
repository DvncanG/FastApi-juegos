from fastapi import FastAPI , HTTPException
juegos = [
        {"id" : 1,
        "nombre" : "Cyberpunk2077",
        "horas_jugadas" : 109.3,
        "plataforma" : "Steam",
        "sistemas_operativos" : ["Windows","Linux"]
        },
        {"id" : 2,
         "nombre" : "Baldur Gates",
         "horas_jugadas" : 185.5,
         "plataforma" : "Steam",
         "sistemas_operativos" : ["Windows","Linux"]
        },
        {"id" : 3,
         "nombre" : "Counter-Strike 2",
         "horas_jugadas" : 1882.8,
         "plataforma" : "Steam",
         "sistemas_operativos" : ["Windows","Linux"]
        },
        {"id" : 4,
         "nombre" : "Sea Of Thieves",
         "horas_jugadas" : 255.1,
         "plataforma" : "Steam",
         "sistemas_operativos" : ["Windows","Linux"]
        },
        {"id" : 5,
         "nombre" : "Hades II",
         "horas_jugadas" : 48.2,
         "plataforma" : "Steam",
         "sistemas_operativos" : ["Windows","Linux"]
        }

]

app = FastAPI()

@app.get("/")
def bienvenido():
    return "Bienvenido a mi Api de juegos!"

@app.get("/juegos")
def all_juegos():
    return juegos 

@app.get("/juegos/{id}")
def get_juego(id : int):
    for juego in juegos:
        if juego["id"] == id:
            return juego
    raise HTTPException(status_code=404, detail="juego no encontrado")





