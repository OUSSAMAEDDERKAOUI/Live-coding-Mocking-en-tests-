from repository import get_user_by_id

def get_user_name(db_session, user_id: int):
    
    user = get_user_by_id(db_session, user_id)
    if user:
        return user.name
    return None
