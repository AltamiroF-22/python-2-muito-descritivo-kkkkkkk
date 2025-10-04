# Projeto Base Python - Clean Architecture + SOLID
# ===============================================

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Carregando variáveis de ambiente
load_dotenv()

# Importações locais
from src.presentation.routes import user_routes, auth_routes
from src.infrastructure.database import engine, Base

# Criação das tabelas
Base.metadata.create_all(bind=engine)

# Inicialização do FastAPI
app = FastAPI(
    title="Projeto Base Python",
    description="Template escalável seguindo Clean Architecture e SOLID",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar domínios
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registro das rotas
app.include_router(user_routes.router, prefix="/api/v1/users", tags=["users"])
app.include_router(auth_routes.router, prefix="/api/v1/auth", tags=["auth"])

# Health check
@app.get("/")
async def health_check():
    return {
        "status": "ok",
        "message": "Projeto Base Python está rodando!",
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )