FROM python:3.10-slim

WORKDIR /app



# RUN pip install --no-cache-dir fastapi uvicorn[standard] sqlalchemy passlib[bcrypt] PyJWT pydantic python-dotenv email-validator pydantic-settings asyncpg psycopg2-binary

COPY requirements.txt .

# Install everything from requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
