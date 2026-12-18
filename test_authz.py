from fastapi.testclient import TestClient
from main import app
client = TestClient(app)

MATRIX = [
    ("A",1,200),
    ("A",3,403),
    ("B",3, 200),
    ("B",1,403),
    ("A",999,404),
]
def test_student_access():
    for tenant,sid ,expected in MATRIX:
        r = client.get(f"/students/{sid}",headers= {"X-tenant":
                                                    tenant})
        assert r.status_code == expected, f"{tenant}{sid}:{r.status_code}!={expected}"
        def test_grades_access():
            for tenant, sid,expected in MATRIX:
                r = client.get(f"/students/{sid}/grades",headers={"X-Tenant":tenant})
            assert r.status_code == expected, f"{tenant}{sid}:{r.status_code}!= {expected}"