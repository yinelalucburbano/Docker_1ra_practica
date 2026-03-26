# Usa una versión oficial de Python preparada para contenedores
FROM python:3.9-slim

# Crea una carpeta llamada /app DENTRO del contenedor y nos ubica ahí
WORKDIR /app

# Copia tu archivo requirements.txt desde tu PC hacia adentro del contenedor
COPY requirements.txt .

# Ejecuta el comando para instalar las librerías que pusimos en el txt
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo el resto de tu código (main.py, models.py, etc.) al contenedor
COPY . .

# Le avisa a Docker que esta aplicación se comunicará por el puerto 8000
EXPOSE 8000

# El comando final que encenderá tu servidor web cuando el contenedor arranque
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]