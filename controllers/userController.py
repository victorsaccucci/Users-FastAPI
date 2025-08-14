from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from services.userService import UserService
from dtos.registerDTO import RegisterUserDTO
from schemas.database import get_db 

router = APIRouter()

@router.post("/", response_model=dict) 
def create_user(register_dto: RegisterUserDTO, db: Session = Depends(get_db)):
    service = UserService(db)
    user = service.create_user(register_dto)
    return {"id": user.id, "username": user.username, "email": user.email}
