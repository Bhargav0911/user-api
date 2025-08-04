## CHANGES.md

### Major Issues Identified:
- No separation of logic and routing
- No input validation or password hashing
- Raw SQL or bad ORM use (assumed)
- Poor file structure and no testability

### What Was Changed:
- Split into routes, services, models, validators
- Added email validation and password hashing
- Used SQLAlchemy ORM for better security
- Modular design for scalability

### Assumptions:
- Used SQLite for demo purposes
- API does not include token auth (not in scope)

### With More Time:
- Add token-based auth (JWT)
- Add unit tests and CI
- Add schema validation (Marshmallow or Pydantic)
- Use Alembic for migrations

### AI Tools Used:
- ChatGPT for scaffolding file structure and cleaning legacy logic.
