from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True)
    role = Column(String)
    content = Column(Text)
    conversation_id = Column(Integer,
        ForeignKey("conversations.id"),
        nullable=False)

    conversation = relationship(
        "Conversation", back_populates="messages")

    conversation = relationship(
     "Conversation",
     back_populates="messages"
    )