from fastapi import FastAPI

app = FastAPI()


employees = [
    {"id": 1, "nom": "rakoto", "post": "DB"},
    {"id": 2, "nom": "Rabe", "post": "DEV Full Stack"},
    {"id": 3, "nom": "Rasoa", "post": "Infra"},
]


@app.get('/')
def show_employee():
    return {"status": "success", "data": employees}
