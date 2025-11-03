from typing import Optional
from fastapi import Request
from strawberry.fastapi import BaseContext
from app.models.user import User
from app.core.security import decode_access_token
from app.core.database import SessionLocal
from sqlmodel import select


class GraphQLContext(BaseContext):
    def __init__(self, request: Request):
        super().__init__()
        self.request = request
        self._current_user: Optional[User] = None

    async def get_current_user(self) -> Optional[User]:
        if self._current_user is not None:
            return self._current_user

        auth_header = self.request.headers.get("authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return None

        token = auth_header.replace("Bearer ", "")
        payload = decode_access_token(token)
        if not payload:
            return None

        user_id = payload.get("sub")
        if not user_id:
            return None

        with SessionLocal() as session:
            statement = select(User).where(User.id == int(user_id))
            user = session.exec(statement).first()
            self._current_user = user
            return user


async def get_graphql_context(request: Request) -> GraphQLContext:
    context = GraphQLContext(request)
    await context.get_current_user()
    return context
