from sqlalchemy import Column, Integer, String
from schemas.database import Base 

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    full_name = Column(String(100))
    hashed_password = Column(String(200), nullable=False)

    def __init__(self, username, email, full_name, hashed_password):
        self.username = username
        self.email = email
        self.full_name = full_name
        self.hashed_password = hashed_password

    def __repr__(self):
        return f"<User(id={self.id}, username={self.username}, email={self.email})>"
