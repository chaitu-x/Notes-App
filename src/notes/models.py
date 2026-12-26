from sqlalchemy import Column, Integer, Text, String, Boolean, ForeignKey, CheckConstraint
from src.utils.db import Base

class NoteModel(Base):
    __tablename__ = "user_notes"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=True)
    content = Column(Text, nullable=True)
    is_pinned = Column(Boolean, default=False)


    __table_args__ = (
        CheckConstraint(
            "title IS NOT NULL OR content IS NOT NULL",
            name="check_title_or_content_not_null"
        ),
    )