from fastapi import FastAPI
from app.core.exceptions import register_exception_handlers
from app.modules.zones.router import router as zones_router
from app.modules.livreurs.router import router as livreurs_router

app = FastAPI(title="TawsilTech-AI - SDMS")

register_exception_handlers(app)
app.include_router(zones_router)
app.include_router(livreurs_router)