from repositories.userRepository import UserRepository
from dtos.registerDTO import RegisterUserDTO
from dtos.userUpdateDTO import UserUpdateDTO
from models.user import User
from sqlalchemy.orm import Session
import hashlib

class UserService:
    def __init__(self, db: Session):
        self.user_repository = UserRepository(db)

    def create_user(self, registerUserDTO: RegisterUserDTO):

        hashed_password = hashlib.sha256(registerUserDTO.password.encode('utf-8')).hexdigest()

        user = User(
        username=registerUserDTO.username,
        email=registerUserDTO.email,
        full_name=registerUserDTO.full_name,
        hashed_password=hashed_password
    )

        return self.user_repository.create(user)

    def get_user_by_id(self, user_id: int):
        return self.user_repository.get_by_id(user_id)

    def get_all_users(self):
        return self.user_repository.get_all()

    def update_user(self, user_id: int, user_data: UserUpdateDTO):
        user = self.user_repository.get_by_id(user_id)
        if not user:
            return None

        # Atualiza os campos enviados
        update_dict = user_data.dict(exclude_unset=True)
        if "password" in update_dict:
            update_dict["hashed_password"] = hashlib.sha256(update_dict.pop("password").encode("utf-8")).hexdigest()

        for key, value in update_dict.items():
            setattr(user, key, value)

        return self.user_repository.update(user)

    def delete_user(self, user: User):
        return self.user_repository.delete(user)
