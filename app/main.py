from app import models, user
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(user.router, tags=["Users"], prefix="/api/users")


@app.get("/api/healthchecker")
def root():
    return {"message": "The API is LIVE!!"}


# KILO PRODUCTION MARKER (intent 18024) — ships through the real CI/CD pipeline
# (GitHub Actions -> docker build -> docker push maninorg/python-crud:<sha> -> k8s deployment)
@app.get("/johon")
def johon_marker():
    from fastapi.responses import JSONResponse
    return JSONResponse(
        {
            "kilo": "johon",
            "marker": "x-kilo: johon",
            "project": "example-python-crud",
            "token": "johon-i18024-2026-12-08T1115Z",
            "pipeline": "github-actions ci-cd.yml docker build+push",
        },
        headers={"x-kilo": "johon", "Cache-Control": "no-store"},
    )
