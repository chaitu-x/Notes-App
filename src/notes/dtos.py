from pydantic import BaseModel, ConfigDict
from datetime import datetime

class NoteSchema(BaseModel):
    title: str | None = None
    content: str | None = None
    is_pinned: bool | None = None

class NoteResponse(BaseModel):
    id: int
    title: str | None = None
    content: str | None = None
    is_pinned: bool
    created_at: datetime
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)