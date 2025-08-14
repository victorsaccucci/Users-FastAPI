from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from services.userService import UserService
from dtos.registerDTO import RegisterUserDTO
from dtos.userResponseDTO import UserResponseDTO
from dtos.userUpdateDTO import UserUpdateDTO
from schemas.database import get_db 
from typing import List
from fastapi import HTTPException

router = APIRouter()

@router.post("/", response_model=dict) 
def create_user(register_dto: RegisterUserDTO, db: Session = Depends(get_db)):
    service = UserService(db)
    user = service.create_user(register_dto)
    return {"id": user.id, "username": user.username, "email": user.email}

@router.get("/", response_model=List[UserResponseDTO])
def get_all_users(db: Session = Depends(get_db)):
    service = UserService(db)
    return service.get_all_users()

@router.get("/{id}", response_model=UserResponseDTO)
def get_user_by_id(id: int, db: Session = Depends(get_db)):
    service = UserService(db)
    user = service.get_user_by_id(id)
    return user

@router.put("/{id}", response_model=UserResponseDTO)
def update_user(id: int, user_data: UserUpdateDTO, db: Session = Depends(get_db)):
    service = UserService(db)
    updated_user = service.update_user(id, user_data)
    if not updated_user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return updated_user