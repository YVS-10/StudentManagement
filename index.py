from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from route.student import router

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(router)

