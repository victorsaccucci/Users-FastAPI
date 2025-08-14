from repositories.userRepository import UserRepository
from dtos.registerDTO import RegisterUserDTO
from models.user import User
from sqlalchemy.orm import Session

class UserService:
    def __init__(self, db: Session):
        self.user_repository = UserRepository(db)

    def create_user(self, registerUserDTO: RegisterUserDTO):
        user = User(username=registerUserDTO.username, email=registerUserDTO.email, full_name=registerUserDTO.full_name, hashed_password=registerUserDTO.password)
        return self.user_repository.create(user)

    def get_user_by_id(self, user_id: int):
        return self.user_repository.get_by_id(user_id)

    def get_all_users(self):
        return self.user_repository.get_all()

    def update_user(self, user: User):
        return self.user_repository.update(user)

    def delete_user(self, user: User):
        return self.user_repository.delete(user)
