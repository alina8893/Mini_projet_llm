from sqlalchemy.orm import Session
from app.models.conversation import Conversation


def create_conversation(db: Session, user_id: int, title: str) -> Conversation:
    conversation = Conversation(user_id=user_id,title=title)
    db.add(conversation) #ajoute en mémoire
    db.commit() # enregistre dans la base de données
    db.refresh(conversation) # récupère l'objet mis à jour depuis la base de données
    return conversation

def get_conversations(db: Session) -> list[Conversation]:
    return db.query(Conversation).all()

def get_conversation(db: Session, conversation_id: int) -> Conversation:
    return db.query(Conversation).filter(Conversation.id == conversation_id).first()


def get_user_conversations(db: Session, user_id: int) -> list[Conversation]:
    return db.query(Conversation).filter(Conversation.user_id == user_id).all()

def update_conversation(db: Session, conversation_id: int, title: str = None) -> Conversation:
    conversation = get_conversation(db, conversation_id)
    if not conversation:
        return None
    if title is not None:
        conversation.title = title
    db.commit()
    db.refresh(conversation)
    return conversation

def delete_conversation(db: Session, conversation_id: int) -> bool:
    conversation = get_conversation(db, conversation_id)
    if not conversation:
        return False
    db.delete(conversation)
    db.commit()
    return True
