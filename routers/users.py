from fastapi import APIRouter, HTTPException
from db import users as users_db
from schemas.user import UserCreate

router = APIRouter(prefix="/users")

@router.get("/")
async def get_users():
    return users_db.get_users()


@router.get("/{user_id}")
async def get_user(user_id: int):
    user = users_db.get_user_by_id(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

"/users/"
@router.post("/")
async def create_user(user: UserCreate):
    return users_db.add_user(user)


"/users/2"
@router.put("/{user_id}")
async def update_user(user_id: int, new_user: UserCreate):
    if not users_db.edit_user(user_id, new_user.username):
        raise HTTPException(status_code=404, detail="User not found")


@router.delete("/{user_id}")
async def delete_user(user_id: int):
    if not users_db.delete_user(user_id):
        raise HTTPException(status_code=404, detail="User not found")












