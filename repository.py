from models import User

def get_user_by_id(db_session, user_id: int):
   
    return db_session.query(User).filter(User.id == user_id).first()
