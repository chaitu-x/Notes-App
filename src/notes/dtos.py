from pydantic import BaseModel

class NoteSchema(BaseModel):
    title: str | None = None
    content: str | None = None
    is_pinned: bool = False