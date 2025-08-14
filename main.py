from fastapi import FastAPI
from controllers.userController import router as user_router

app = FastAPI(
    title="API de Usuários",
    version="1.0",
    description="API de Usuários utilizando FastAPI e arquitetura MVC"
)

app.include_router(user_router, prefix="/user")

@app.get("/")
def root(): 
    return{"message": "API Funcionando!"}