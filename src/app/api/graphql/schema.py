import strawberry
from typing import List, Optional
from strawberry.types import Info
from app.api.graphql.types import (
    FolderType,
    TodoType,
    FolderInput,
    TodoInput,
    TodoUpdateInput,
)
from app.api.graphql.context import GraphQLContext
from app.core.database import SessionLocal
from app.repositories import FolderRepository, TodoRepository
from app.services import FolderService, TodoService


@strawberry.type
class Query:
    @strawberry.field
    def folders(self, info: Info[GraphQLContext, None]) -> List[FolderType]:
        context: GraphQLContext = info.context
        user = context._current_user
        if not user:
            raise Exception("Not authenticated")

        with SessionLocal() as session:
            repo = FolderRepository(session)
            folders = repo.get_by_user(user.id)
            return [
                FolderType(
                    id=f.id, name=f.name, user_id=f.user_id, created_at=f.created_at
                )
                for f in folders
            ]

    @strawberry.field
    def folder(self, info: Info[GraphQLContext, None], id: int) -> Optional[FolderType]:
        context: GraphQLContext = info.context
        user = context._current_user
        if not user:
            raise Exception("Not authenticated")

        with SessionLocal() as session:
            folder_repo = FolderRepository(session)
            service = FolderService(folder_repo)
            folder = service.get_folder(id, user)
            return FolderType(
                id=folder.id,
                name=folder.name,
                user_id=folder.user_id,
                created_at=folder.created_at,
            )

    @strawberry.field
    def todos_by_folder(
        self, info: Info[GraphQLContext, None], folder_id: int
    ) -> List[TodoType]:
        context: GraphQLContext = info.context
        user = context._current_user
        if not user:
            raise Exception("Not authenticated")

        with SessionLocal() as session:
            todo_repo = TodoRepository(session)
            folder_repo = FolderRepository(session)
            service = TodoService(todo_repo, folder_repo)
            todos = service.list_todos_by_folder(folder_id, user)
            return [
                TodoType(
                    id=t.id,
                    title=t.title,
                    description=t.description,
                    completed=t.completed,
                    folder_id=t.folder_id,
                    created_at=t.created_at,
                )
                for t in todos
            ]

    @strawberry.field
    def todo(self, info: Info[GraphQLContext, None], id: int) -> Optional[TodoType]:
        context: GraphQLContext = info.context
        user = context._current_user
        if not user:
            raise Exception("Not authenticated")

        with SessionLocal() as session:
            todo_repo = TodoRepository(session)
            folder_repo = FolderRepository(session)
            service = TodoService(todo_repo, folder_repo)
            todo = service.get_todo(id, user)
            return TodoType(
                id=todo.id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                folder_id=todo.folder_id,
                created_at=todo.created_at,
            )


@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_folder(
        self, info: Info[GraphQLContext, None], input: FolderInput
    ) -> FolderType:
        context: GraphQLContext = info.context
        user = context._current_user
        if not user:
            raise Exception("Not authenticated")

        with SessionLocal() as session:
            repo = FolderRepository(session)
            service = FolderService(repo)
            folder = service.create_folder(input.name, user)
            return FolderType(
                id=folder.id,
                name=folder.name,
                user_id=folder.user_id,
                created_at=folder.created_at,
            )

    @strawberry.mutation
    def update_folder(
        self, info: Info[GraphQLContext, None], id: int, input: FolderInput
    ) -> FolderType:
        context: GraphQLContext = info.context
        user = context._current_user
        if not user:
            raise Exception("Not authenticated")

        with SessionLocal() as session:
            repo = FolderRepository(session)
            service = FolderService(repo)
            folder = service.update_folder(id, input.name, user)
            return FolderType(
                id=folder.id,
                name=folder.name,
                user_id=folder.user_id,
                created_at=folder.created_at,
            )

    @strawberry.mutation
    def delete_folder(self, info: Info[GraphQLContext, None], id: int) -> bool:
        context: GraphQLContext = info.context
        user = context._current_user
        if not user:
            raise Exception("Not authenticated")

        with SessionLocal() as session:
            repo = FolderRepository(session)
            service = FolderService(repo)
            service.delete_folder(id, user)
            return True

    @strawberry.mutation
    def create_todo(
        self, info: Info[GraphQLContext, None], input: TodoInput
    ) -> TodoType:
        context: GraphQLContext = info.context
        user = context._current_user
        if not user:
            raise Exception("Not authenticated")

        with SessionLocal() as session:
            todo_repo = TodoRepository(session)
            folder_repo = FolderRepository(session)
            service = TodoService(todo_repo, folder_repo)
            todo = service.create_todo(
                input.title, input.description, input.folder_id, user
            )
            return TodoType(
                id=todo.id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                folder_id=todo.folder_id,
                created_at=todo.created_at,
            )

    @strawberry.mutation
    def update_todo(
        self, info: Info[GraphQLContext, None], id: int, input: TodoUpdateInput
    ) -> TodoType:
        context: GraphQLContext = info.context
        user = context._current_user
        if not user:
            raise Exception("Not authenticated")

        with SessionLocal() as session:
            todo_repo = TodoRepository(session)
            folder_repo = FolderRepository(session)
            service = TodoService(todo_repo, folder_repo)
            todo = service.update_todo(
                id, input.title, input.description, input.completed, user
            )
            return TodoType(
                id=todo.id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                folder_id=todo.folder_id,
                created_at=todo.created_at,
            )

    @strawberry.mutation
    def toggle_todo(self, info: Info[GraphQLContext, None], id: int) -> TodoType:
        context: GraphQLContext = info.context
        user = context._current_user
        if not user:
            raise Exception("Not authenticated")

        with SessionLocal() as session:
            todo_repo = TodoRepository(session)
            folder_repo = FolderRepository(session)
            service = TodoService(todo_repo, folder_repo)
            todo = service.toggle_todo(id, user)
            return TodoType(
                id=todo.id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                folder_id=todo.folder_id,
                created_at=todo.created_at,
            )

    @strawberry.mutation
    def delete_todo(self, info: Info[GraphQLContext, None], id: int) -> bool:
        context: GraphQLContext = info.context
        user = context._current_user
        if not user:
            raise Exception("Not authenticated")

        with SessionLocal() as session:
            todo_repo = TodoRepository(session)
            folder_repo = FolderRepository(session)
            service = TodoService(todo_repo, folder_repo)
            service.delete_todo(id, user)
            return True


schema = strawberry.Schema(query=Query, mutation=Mutation)
