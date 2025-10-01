from fastapi import FastAPI
import fastapi
from fastapi.responses import RedirectResponse


app = FastAPI()

@app.get("/")
def redirect_to_docs():
    return RedirectResponse(url="/docs")

@app.get("/data")
def return_data():
    return {"name" : "Anshul Sharma"}
