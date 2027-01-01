from fastapi import APIRouter, Depends, status
from src.notes import controller
from src.notes.dtos import NoteSchema, NoteResponse
from src.utils.db import get_db
from sqlalchemy.orm import Session

notes_routes = APIRouter(prefix="/notes")

# POST
@notes_routes.post("/create", status_code=status.HTTP_201_CREATED, response_model=NoteResponse)
def create_note(body:NoteSchema, db:Session =Depends(get_db)):
    return controller.create_note(body, db)

#GET
@notes_routes.get("/all_notes", status_code=status.HTTP_200_OK, response_model=list[NoteResponse])
def get_all_notes(db:Session =Depends(get_db)):
    return controller.get_notes(db)

#GET WITH ID
@notes_routes.get("/one_note/{note_id}", status_code=status.HTTP_200_OK, response_model=NoteResponse)
def get_one_note(note_id:int, db:Session =Depends(get_db)):
    return controller.get_one_note(note_id, db)

#PATCH
@notes_routes.patch("/update/{note_id}", status_code=status.HTTP_200_OK, response_model=NoteResponse)
def update_note(body:NoteSchema, note_id:int, db:Session =Depends(get_db)):
    return controller.update_note(body, note_id, db)

#DELETE BY ID
@notes_routes.delete("/delete/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id:int, db:Session =Depends(get_db)):
    return controller.delete_note(note_id, db)