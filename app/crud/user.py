from sqlalchemy.orm import Session
from app.models.user import User
from app.security import hash_password

def create_user(db: Session, email: str, password: str) -> User:
    password_hash = hash_password(password)
    user = User(email=email, password_hash=hash_password(password))
    
    db.add(user) #ajoute en mémoire
    db.commit() # enregistre dans la base de données
    db.refresh(user) # récupère l'objet mis à jour depuis la base de données
    return user

def get_users(db: Session) -> list[User]:
    return db.query(User).all()

def get_user(db: Session, user_id: int) -> User:
    return db.query(User).filter(User.id == user_id).first( )

def update_user(db: Session, user_id: int, email: str = None, password: str = None) -> User:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return None
    if email:
        user.email = email
    if password:
        user.password_hash = hash_password(password)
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