from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import secrets

app = FastAPI(title="Minha API")

USERS_DB = {
    "joao@gmail.com": {
        "password": "Teste1",
        "name": "Joao Martins",
        "id": 1,
    },
    "rui@exemplo.com": {
        "password": "password",
        "name": "Rui Costa",
        "id": 2,
    },
}

# opcional: guardar tokens emitidos (para testar auth depois)
TOKENS = {}  # token -> email


class LoginRequest(BaseModel):
    email: str
    password: str


class LoginResponse(BaseModel):
    token: str
    user: dict


@app.post("/login", response_model=LoginResponse)
def login(payload: LoginRequest):
    email = payload.email.strip().lower()

    user = USERS_DB.get(email)
    if not user or user["password"] != payload.password:
        raise HTTPException(status_code=401, detail="Email ou password inválidos")

    token = secrets.token_urlsafe(32)
    TOKENS[token] = email

    return {
        "token": token,
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": email,
        },
    }