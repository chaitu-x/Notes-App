from fastapi import FastAPI
from src.utils.db import Base, engine
from src.notes.models import NoteModel
from src.notes.router import notes_routes
from src.users.router import users_routes

Base.metadata.create_all(engine)

app = FastAPI(title="NOTES APP BACKEND")
app.include_router(notes_routes)
app.include_router(users_routes)