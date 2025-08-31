from app.db import AsyncSessionLocal
from app.models import UserDB

async def create_users():
    async with AsyncSessionLocal() as session:
        users = []
        for i in range(1, 10001):
            profession = "AI Developer" if i % 2 == 0 else "Web Developer"
            user = UserDB(profession=profession)
            users.append(user)
        session.add_all(users)
        await session.commit()