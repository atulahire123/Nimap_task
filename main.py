from fastapi import FastAPI
from app.auth.routes import router as auth_router
from app.documents.routes import router as docs_router
from app.rag.routes import router as rag_router

app = FastAPI(title="Financial Document Management API")

# Register routers
app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(docs_router, prefix="/documents", tags=["Documents"])
app.include_router(rag_router, prefix="/rag", tags=["RAG"])
