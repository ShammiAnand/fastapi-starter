# FastAPI Starter

Production-grade FastAPI backend with SQLModel, Alembic, PostgreSQL, REST & GraphQL.

## Features

- **FastAPI** - Modern async web framework
- **SQLModel** - Type-safe ORM with Pydantic integration
- **Alembic** - Database migrations
- **PostgreSQL** - Production database
- **JWT Authentication** - Secure token-based auth
- **REST API** - Full CRUD endpoints
- **GraphQL** - Strawberry GraphQL integration
- **Repository Pattern** - Abstracted data access
- **Service Layer** - Business logic separation
- **Structured Logging** - JSON logs with correlation IDs
- **Docker Compose** - Easy PostgreSQL setup

## Quick Start

### 1. Setup

```bash
# Copy environment file
cp .env.example .env

# Install dependencies
make install

# Start PostgreSQL
make docker-up

# Run migrations
make migrate
```

### 2. Run Application

```bash
# Development mode (auto-reload)
make dev

# Production mode
make run
```

### 3. Access

- **API Docs**: http://localhost:8000/docs
- **GraphQL Playground**: http://localhost:8000/graphql
- **Health Check**: http://localhost:8000/health

## API Overview

### REST Endpoints

**Authentication**
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login (returns JWT token)

**Folders**
- `GET /api/v1/folders` - List user's folders
- `POST /api/v1/folders` - Create folder
- `GET /api/v1/folders/{id}` - Get folder
- `PUT /api/v1/folders/{id}` - Update folder
- `DELETE /api/v1/folders/{id}` - Delete folder

**Todos**
- `GET /api/v1/todos/folder/{folder_id}` - List todos in folder
- `POST /api/v1/todos` - Create todo
- `GET /api/v1/todos/{id}` - Get todo
- `PUT /api/v1/todos/{id}` - Update todo
- `POST /api/v1/todos/{id}/toggle` - Toggle completion
- `DELETE /api/v1/todos/{id}` - Delete todo

### GraphQL

**Queries**
- `folders` - List all folders
- `folder(id)` - Get single folder
- `todosByFolder(folderId)` - List todos in folder
- `todo(id)` - Get single todo

**Mutations**
- `createFolder(input)` - Create folder
- `updateFolder(id, input)` - Update folder
- `deleteFolder(id)` - Delete folder
- `createTodo(input)` - Create todo
- `updateTodo(id, input)` - Update todo
- `toggleTodo(id)` - Toggle completion
- `deleteTodo(id)` - Delete todo

## Database Migrations

```bash
# Create migration
make migration msg="add new field"

# Apply migrations
make migrate

# Rollback last migration
make downgrade
```

## Development

```bash
# Format code
make format

# Lint code
make lint

# Clean cache
make clean
```

## Authentication

All authenticated endpoints require JWT token in header:
```
Authorization: Bearer <your-token>
```

### Example: Register & Login

```bash
# Register
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "secure123"}'

# Login
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "secure123"}'

# Use returned token
curl http://localhost:8000/api/v1/folders \
  -H "Authorization: Bearer <token>"
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://...` |
| `SECRET_KEY` | JWT secret key | **Change in production!** |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiry time | `30` |
| `ENVIRONMENT` | Environment (dev/staging/prod) | `development` |
| `DEBUG` | Enable debug mode | `true` |

## Architecture

### Repository Pattern
Abstracts database operations, making services testable:
```python
class FolderRepository(BaseRepository[Folder]):
    def get_by_user(self, user_id: int) -> List[Folder]:
        ...
```

### Service Layer
Contains business logic, uses repositories:
```python
class FolderService:
    def create_folder(self, name: str, user: User) -> Folder:
        folder = Folder(name=name, user_id=user.id)
        return self.repository.create(folder)
```

### Dependency Injection
FastAPI's `Depends()` wires everything together:
```python
def get_folder_service(
    repo: FolderRepository = Depends(get_folder_repository)
) -> FolderService:
    return FolderService(repo)
```

## License

MIT
