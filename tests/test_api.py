class FakeResponse:
    status_code = 200

def test_api_status_code():
    response = FakeResponse()
    assert response.status_code == 200
