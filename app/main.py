from fastapi import FastAPI

from app.routes import equipos
from app.routes import jugadores
from app.routes import partidos
from app.routes import estadisticas
from app.routes import plantillas
from app.routes import metricas
from app.routes import predicciones

# Routers avanzados
from app.routes.supermanager import router as supermanager_router
from app.routes.clasificaciones import router as clasificaciones_router
from app.routes.analytics import router as analytics_router


app = FastAPI(title="M-Data ACB Pro API", version="1.0.0")

# Registrar routers
app.include_router(equipos.router, prefix="/equipos", tags=["Equipos"])
app.include_router(jugadores.router, prefix="/jugadores", tags=["Jugadores"])
app.include_router(partidos.router, prefix="/partidos", tags=["Partidos"])
app.include_router(estadisticas.router, prefix="/estadisticas", tags=["Estadísticas Jugador-Partido"])
app.include_router(plantillas.router, prefix="/plantillas", tags=["Plantillas por Temporada"])
app.include_router(metricas.router, prefix="/metricas", tags=["Métricas Avanzadas"])
app.include_router(predicciones.router, prefix="/predicciones", tags=["Predicciones"])

# Routers avanzados (CORREGIDO)
app.include_router(supermanager_router, prefix="/supermanager", tags=["Supermanager"])
app.include_router(clasificaciones_router, prefix="/clasificaciones", tags=["Clasificaciones"])
app.include_router(analytics_router, prefix="/analytics", tags=["Analytics"])


@app.get("/")
def root():
    return {"status": "ok", "api": "M-Data ACB Pro"}