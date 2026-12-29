from src.notes.dtos import NoteSchema
from sqlalchemy.orm import Session
from src.notes.models import NoteModel
from fastapi import HTTPException

# POST
def create_note(body:NoteSchema, db:Session):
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
        raise  HTTPException(404, detail="Note Id is Incorrect.")
    
    return one_note

#PUT
def update_note(body:NoteSchema, note_id:int, db:Session):
    one_note = db.get(NoteModel, note_id)
    if not one_note:
            raise  HTTPException(404, detail="Note Id is Incorrect.")

    update_data = body.model_dump(exclude_unset=True)
    for field, value in update_data.items():
         setattr(one_note, field, value)


    db.commit()
    db.refresh(one_note)

    return one_note

#DELETE BY ID
def delete_note(note_id:int, db:Session):
     one_note = db.get(NoteModel, note_id)
     if not one_note:
          raise HTTPException(404, detail="Note Id is Incorrect.")

     db.delete(one_note)
     db.commit()

     return None