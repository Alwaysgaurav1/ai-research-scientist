# API Documentation

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

Currently using development mode with `X-User-ID` header. Authentication will be added in a future phase.

## Common Response Formats

### Success Response
```json
{
  "message": "Operation completed successfully"
}
```

### Error Response
```json
{
  "detail": "Error description",
  "error_code": "VALIDATION_ERROR"
}
```

### Paginated Response
```json
{
  "items": [...],
  "total": 100,
  "page": 1,
  "page_size": 20,
  "total_pages": 5
}
```

## Endpoints

### Health

#### `GET /health`

Check system health and service connectivity.

**Response** `200 OK`
```json
{
  "status": "healthy",
  "services": {
    "database": "up",
    "redis": "up",
    "qdrant": "up"
  },
  "timestamp": "2024-01-15T10:30:00Z"
}
```

---

### Projects

#### `POST /projects`

Create a new research project.

**Request Body**
```json
{
  "title": "Real-Time De Novo Peptide Sequencing",
  "research_question": "How can de novo peptide sequencing be optimized for real-time inference?",
  "description": "Investigating ML approaches for faster peptide identification",
  "settings": {}
}
```

**Response** `201 Created`
```json
{
  "id": "uuid",
  "user_id": null,
  "title": "Real-Time De Novo Peptide Sequencing",
  "research_question": "How can de novo peptide sequencing be optimized for real-time inference?",
  "description": "...",
  "status": "active",
  "settings": {},
  "paper_count": 0,
  "hypothesis_count": 0,
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

#### `GET /projects`

List projects with pagination.

**Query Parameters**
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| page | int | 1 | Page number |
| page_size | int | 20 | Items per page |

**Response** `200 OK` — Paginated list of projects.

#### `GET /projects/{project_id}`

Get a single project by ID.

**Response** `200 OK` — Project object.
**Response** `404 Not Found` — Project not found.

#### `PATCH /projects/{project_id}`

Update project fields.

**Request Body** — Any subset of project fields.

**Response** `200 OK` — Updated project.

#### `DELETE /projects/{project_id}`

Delete a project.

**Response** `204 No Content`

---

### Research (Phase 5+)

All research endpoints accept requests but return `501 Not Implemented` until the research orchestrator is built.

#### `POST /research/analyze`
#### `POST /research/search`
#### `POST /research/synthesize`
#### `POST /research/gaps`
#### `POST /research/hypotheses`
#### `POST /research/experiments`
#### `POST /research/report`

---

### Documents (Phase 2+)

#### `POST /documents/upload`
#### `POST /documents/ingest`

---

### Papers (Phase 2+)

#### `GET /papers/{paper_id}`
#### `POST /papers/search`
#### `POST /papers/compare`

---

### Citations (Phase 5+)

#### `GET /citations/{citation_id}`

---

### Evaluation (Phase 12+)

#### `POST /evaluation/run`
#### `GET /evaluation/results`

## Rate Limiting

API requests are rate-limited to 100 requests per 60-second window per IP address. When exceeded, the API returns:

```
HTTP 429 Too Many Requests
```

## OpenAPI / Swagger

Interactive API documentation is available at:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
