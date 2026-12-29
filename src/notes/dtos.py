from pydantic import BaseModel, ConfigDict

class NoteSchema(BaseModel):
    title: str | None = None
    content: str | None = None
    is_pinned: bool | None = None

class NoteResponse(BaseModel):
    id: int
    title: str | None = None
    content: str | None = None
    is_pinned: bool

    model_config = ConfigDict(from_attributes=True)