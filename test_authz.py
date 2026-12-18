from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# (tenant, role, user_id, method, path, expected_status)
MATRIX = [
    # student reads own record and own grades
    ("A", "student", 1, "GET", "/students/1", 200),
    ("A", "student", 1, "GET", "/students/1/grades", 200),
    # student cannot read a classmate in the same tenant
    ("A", "student", 1, "GET", "/students/2", 403),
    ("A", "student", 1, "GET", "/students/2/grades", 403),
    # student cannot read another tenant at all
    ("A", "student", 1, "GET", "/students/3", 403),
    # staff reads any student in own tenant, not another tenant
    ("A", "staff", 101, "GET", "/students/2", 200),
    ("A", "staff", 101, "GET", "/students/2/grades", 200),
    ("A", "staff", 101, "GET", "/students/3", 403),
    # admin reads own tenant only
    ("A", "admin", 900, "GET", "/students/2", 200),
    ("A", "admin", 900, "GET", "/students/3", 403),
    # list is admin only, and scoped to the tenant
    ("A", "admin", 900, "GET", "/students", 200),
    ("A", "staff", 101, "GET", "/students", 403),
    ("A", "student", 1, "GET", "/students", 403),
    # unknown student
    ("A", "admin", 900, "GET", "/students/999", 404),
]


def test_matrix():
    failures = []
    for tenant, role, user_id, method, path, expected in MATRIX:
        r = client.request(
            method,
            path,
            headers={
                "X-Tenant": tenant,
                "X-Role": role,
                "X-User-Id": str(user_id),
            },
        )
        if r.status_code != expected:
            failures.append(f"{tenant}/{role}/{user_id} {path}: {r.status_code} != {expected}")
    assert not failures, "\n".join(failures)