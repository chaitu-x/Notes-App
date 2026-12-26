from fastapi import APIRouter, Depends
from src.notes import controller
from src.notes.dtos import NoteSchema
from src.utils.db import get_db

notes_routes = APIRouter(prefix="/notes")

@notes_routes.post("/create")
def create_note(body:NoteSchema, db=Depends(get_db)):
    return controller.create_note(body, db)