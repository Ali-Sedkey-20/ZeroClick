from fastapi.testclient import TestClient
import json
from main import app
from test_authz import MATRIX

client = TestClient(app)

cases = []
passed = 0

for row in MATRIX:
    if len(row) == 6:
        tenant, role, user_id, method, path, expected = row
    else:
        tenant, role, user_id, path, expected = row
        method = "GET"

    response = client.request(
        method,
        path,
        headers={"X-Tenant": tenant, "X-Role": role, "X-User-Id": str(user_id)},
    )
    ok = response.status_code == expected
    if ok:
        passed = passed + 1
    cases.append({
        "tenant": tenant,
        "role": role,
        "user_id": user_id,
        "method": method,
        "path": path,
        "expected": expected,
        "actual": response.status_code,
        "verdict": "PASS" if ok else "FAIL",
    })

summary = {
    "tool": "ZeroClick",
    "total_cases": len(cases),
    "passed": passed,
    "failed": len(cases) - passed,
    "all_passed": passed == len(cases),
    "cases": cases,
}

with open("report.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

print(f"ZeroClick: {passed}/{len(cases)} cases passed")
for c in cases:
    print(f"{c['verdict']:4} {c['role']:7} {c['path']:28} expected {c['expected']} got {c['actual']}")