import pytest
import uuid
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_create_project(client: AsyncClient):
    payload = {
        "title": "Test Project",
        "research_question": "What is the meaning of testing in software?",
        "description": "A valid test project"
    }
    response = await client.post("/api/v1/projects", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Project"
    assert "id" in data

@pytest.mark.asyncio
async def test_list_projects(client: AsyncClient):
    await client.post("/api/v1/projects", json={
        "title": "Proj 1",
        "research_question": "Long enough question text?"
    })
    response = await client.get("/api/v1/projects")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert len(data["items"]) >= 1

@pytest.mark.asyncio
async def test_get_project(client: AsyncClient):
    create_resp = await client.post("/api/v1/projects", json={
        "title": "Target Proj",
        "research_question": "Question text here"
    })
    proj_id = create_resp.json()["id"]
    
    get_resp = await client.get(f"/api/v1/projects/{proj_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["title"] == "Target Proj"

@pytest.mark.asyncio
async def test_update_project(client: AsyncClient):
    create_resp = await client.post("/api/v1/projects", json={
        "title": "Target Proj",
        "research_question": "Question text here"
    })
    proj_id = create_resp.json()["id"]
    
    update_resp = await client.patch(f"/api/v1/projects/{proj_id}", json={
        "title": "Updated Proj"
    })
    assert update_resp.status_code == 200
    assert update_resp.json()["title"] == "Updated Proj"

@pytest.mark.asyncio
async def test_delete_project(client: AsyncClient):
    create_resp = await client.post("/api/v1/projects", json={
        "title": "To delete",
        "research_question": "Question text here"
    })
    proj_id = create_resp.json()["id"]
    
    del_resp = await client.delete(f"/api/v1/projects/{proj_id}")
    assert del_resp.status_code == 204
    
    get_resp = await client.get(f"/api/v1/projects/{proj_id}")
    assert get_resp.status_code == 404

@pytest.mark.asyncio
async def test_create_project_validation(client: AsyncClient):
    payload = {
        "title": "T",
        "research_question": "short"
    }
    response = await client.post("/api/v1/projects", json=payload)
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_get_nonexistent_project(client: AsyncClient):
    fake_id = str(uuid.uuid4())
    response = await client.get(f"/api/v1/projects/{fake_id}")
    assert response.status_code == 404