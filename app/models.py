from sqlalchemy import Column, Integer, String 
from sqlalchemy.ext.declarative import declarative_base 
# Es algo distintivo de SQLAlchemy para convertir en una base de datos 
Base = declarative_base() 
# Crea la tabla usuarios 
class User(Base): 
    __tablename__ = "users" 
    
    # Aquí definimos las columnas de nuestra tabla
    id = Column(Integer, primary_key=True, index=True) 
    name = Column(String, index=True) 
    age = Column(Integer)