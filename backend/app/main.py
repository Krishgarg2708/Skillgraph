from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.core.config import settings
from app.core.middleware import SecurityHeadersMiddleware
from app.api import auth, evidence, orgs, intelligence, platform, assessments, graph, profile, skills

app=FastAPI(title="SkillGraph API",version="1.0.0",description="Evidence-backed skill intelligence platform")
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(CORSMiddleware,allow_origins=settings.cors_origins,allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
for router in [auth.router,evidence.router,orgs.router,intelligence.router,platform.router,assessments.router,graph.router,profile.router,skills.router]:
    app.include_router(router,prefix="/api")

@app.get("/health")
def health(): return {"status":"ok","service":"skillgraph-api"}

@app.exception_handler(Exception)
async def unhandled_exception_handler(request,exc):
    return JSONResponse(status_code=500,content={"detail":"Internal server error"})
