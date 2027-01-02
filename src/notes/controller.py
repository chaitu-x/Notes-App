from src.notes.dtos import NoteSchema
from sqlalchemy.orm import Session
from src.notes.models import NoteModel
from fastapi import HTTPException, status

# POST
def create_note(body:NoteSchema, db:Session):
    title_empty = not body.title or not body.title.strip()
    content_empty = not body.content or not body.content.strip()
    if title_empty and content_empty:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Note must have at least a title or content.")
    
    data = body.model_dump(exclude_unset=True)
    new_note = NoteModel(**data)

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note

#GET
def get_notes(db:Session):
    notes = db.query(NoteModel).all()
    return notes

#GET WITH ID
def get_one_note(note_id:int, db:Session):
    one_note = db.get(NoteModel, note_id)
    if not one_note:
        raise  HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found.")
    
    return one_note

#PATCH
def update_note(body:NoteSchema, note_id:int, db:Session):
    one_note = db.get(NoteModel, note_id)
    if not one_note:
            raise  HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found.")

    update_data = body.model_dump(exclude_unset=True)
    for field, value in update_data.items():
         setattr(one_note, field, value)

    title_empty = not one_note.title or not one_note.title.strip()
    content_empty = not one_note.content or not one_note.content.strip()
    if title_empty and content_empty:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Note must have at least a title or content.")


    db.commit()
    db.refresh(one_note)

    return one_note

#DELETE BY ID
def delete_note(note_id:int, db:Session):
     one_note = db.get(NoteModel, note_id)
     if not one_note:
          raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found.")

     db.delete(one_note)
     db.commit()

     return None