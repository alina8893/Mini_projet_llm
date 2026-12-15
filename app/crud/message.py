from sqlalchemy.orm import Session
from app.models.message import Message
from app.models.conversation import Conversation

def create_message(db: Session, role: str,
        content: str, conversation_id: int):
    msg = Message(role=role, content=content,
        conversation_id=conversation_id)
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg


def get_messages(db: Session) -> list[Message]:
    return db.query(Message).all()  

def get_message(db: Session, message_id: int) -> Message:
    return db.query(Message).filter(Message.id == message_id).first()   

def get_conversation_messages(db: Session, conversation_id: int) -> list[Message]:
    return db.query(Message).filter(Message.conversation_id == conversation_id).all()

def get_messages_by_conversation(
    db: Session,
    conversation_id: int) -> list[Message]:
    return db.query(Message).filter(
        Message.conversation_id == conversation_id
    ).order_by(Message.id).all()   

def get_filtered_messages(
    db: Session,
    message_id: int = None,
    user_id: int = None
) -> list[Message]:
    query = db.query(Message).join(Conversation)

    if message_id is not None:
        query = query.filter(Message.id == message_id)

    if user_id is not None:
        query = query.filter(Conversation.user_id == user_id)

    return query.all()

def update_message(db: Session, message_id: int, content: str = None) -> Message:
    message = get_message(db, message_id)
    if not message:
        return None
    if content is not None:
        message.content = content
    db.commit()
    db.refresh(message)
    return message

def delete_message(db: Session, message_id: int) -> bool:
    message = get_message(db, message_id)
    if not message:
        return False
    db.delete(message)
    db.commit()
    return True

