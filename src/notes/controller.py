from src.notes.dtos import NoteSchema
from sqlalchemy.orm import Session
from src.notes.models import NoteModel

def create_note(body:NoteSchema, db:Session):
    data = body.model_dump()
    new_note = NoteModel(title = data["title"], 
                         content = data["content"], 
                         is_pinned = data["is_pinned"])

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return {"Status":"Note created successfully.", "data":new_note}