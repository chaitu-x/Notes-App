from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_notes_crud():
    # 1. CREATE (POST)
    create_res = client.post("/notes/create",
        json={"title": "Pytest Note", "content": "Testing CRUD", "is_pinned": False})
    
    assert create_res.status_code == 201
    created_data = create_res.json()
    assert created_data["title"] == "Pytest Note"
    note_id = created_data["id"]

    # 2. GET ALL
    all_res = client.get("/notes/all_notes")
    assert all_res.status_code == 200
    assert isinstance(all_res.json(), list)

    # 3. GET ONE BY ID
    one_res = client.get(f"/notes/one_note/{note_id}")
    assert one_res.status_code == 200
    assert one_res.json()["id"] == note_id

    # 4. UPDATE (PATCH)
    update_res = client.patch(
        f"/notes/update/{note_id}",
        json={"is_pinned": True}
    )
    assert update_res.status_code == 200
    assert update_res.json()["is_pinned"] is True
    assert update_res.json()["title"] == "Pytest Note"  # Unchanged field preserved

    # 5. DELETE
    delete_res = client.delete(f"/notes/delete/{note_id}")
    assert delete_res.status_code == 204

    # 6. VERIFY 404 AFTER DELETE
    missing_res = client.get(f"/notes/one_note/{note_id}")
    assert missing_res.status_code == 404