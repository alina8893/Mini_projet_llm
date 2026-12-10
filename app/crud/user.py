from sqlalchemy.orm import Session
from app.models.user import User

def create_user(db: Session, email: str, password_hash: str) -> User:
    user = User(email=email, password_hash=password_hash)
    db.add(user) #ajoute en mémoire
    db.commit() # enregistre dans la base de données
    db.refresh(user) # récupère l'objet mis à jour depuis la base de données
    return user

def get_users(db: Session) -> list[User]:
    return db.query(User).all()

def get_user(db: Session, user_id: int) -> User:
    return db.query(User).filter(User.id == user_id).first( )

def update_user(db: Session, user_id: int, email: str = None, password_hash: str = None) -> User:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return None
    if email:
        user.email = email
    if password_hash:
        user.password_hash = password_hash
    db.commit()
    db.refresh(user)
    return user

def delete_user(db: Session, user_id: int) -> bool: 
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return False
    db.delete(user)
    db.commit()
    return True