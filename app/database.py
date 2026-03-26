# Este archivo realiza la configuracion de un "puente" entra la base de datos y el codigo
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Esta es la direcciones de la base de datos para poder encontrarla, postgrestql es el motor a usar, sigue con las credenciales de acceso
#host.docker.internal indica que debe buscar la base de datos en el host y no dentro del mismo contenedor,5432: El puerto estándar de PostgreSQL.
#mydb: El nombre de la base de datos específica.
DATABASE_URL = "postgresql://user:password@host.docker.internal:5432/mydb"

#Establece la conexion no inmediata sino que sabe como comunicarse con la base de datos
engine = create_engine(DATABASE_URL)

# Me indica como va a hacer la comunicacion con la base de datos al hacer algo o estar en una session, y se definen cosas como el autocommit false, etc
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
