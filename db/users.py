from db.base import db, cursor
from schemas.user import User, UserCreate
from datetime import datetime


def get_users():
    query = """
    SELECT * FROM users
    """
    cursor.execute(query)
    users = cursor.fetchall()
    users_obj = []
    for user in users:
        user_obj = User(id=user[0],
                        username=user[1],
                        created_at=datetime.strptime(user[2], '%Y-%m-%d %H:%M:%S'),
                        )
        users_obj.append(user_obj)
    return users_obj


def get_user_by_id(user_id: int):
    query = """
    SELECT * FROM users WHERE id = ?
    """
    cursor.execute(query, (user_id, ))
    user = cursor.fetchone()
    if user is None:
        return None
    user = User(id=user[0],
                username=user[1],
                created_at=datetime.strptime(user[2], '%Y-%m-%d %H:%M:%S')
                )
    return user

def add_user(user: UserCreate):
    query = """
    INSERT INTO users (username)
    VALUES (?)
    RETURNING id
    """
    cursor.execute(query, (user.username,))
    user_id = cursor.fetchone()
    db.commit()
    return user_id


def edit_user(user_id: int, new_username: str):
    query = f"""
    UPDATE users
    SET username = ?
    WHERE id = ?
    """
    cursor.execute(query, (new_username, user_id))
    db.commit()
    return cursor.rowcount


def delete_user(user_id: int):
    query = """
    DELETE FROM users
    WHERE id = ?
    """
    cursor.execute(query, (user_id,))
    db.commit()
    return cursor.rowcount


print(get_users())
# print(add_user(UserCreate(username='admin')))
# print(add_user(UserCreate(username='student')))
print(get_users())
print(get_user_by_id(3))
print(get_user_by_id(2))
print(edit_user(3, "administrator"))
print(delete_user(4))
print(get_users())








