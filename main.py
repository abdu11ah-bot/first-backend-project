from fastapi import FastAPI
from routers import auth, item
from database import Base, engine
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)


app = FastAPI(title="Restart Backend Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # frontend origin (use specific in production)
    allow_credentials=True,
    allow_methods=["*"],  # allows OPTIONS, POST, GET, etc
    allow_headers=["*"],
)
app.include_router(auth.router)
app.include_router(item.router)
