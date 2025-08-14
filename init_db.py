from schemas.database import Base, engine
from models.user import User  # IMPORTANTE: precisa importar para registrar o modelo no Base

print("Criando tabelas no banco...")
Base.metadata.create_all(bind=engine)
print("Tabelas criadas com sucesso!")
