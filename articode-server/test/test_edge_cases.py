import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


@pytest.mark.asyncio
async def test_edge_cases_endpoint():
    from src.api.edge_cases import edge_cases_endpoint, EdgeCasesRequest
    request = EdgeCasesRequest(text="The API returns user data.")
    result = await edge_cases_endpoint(request)
    assert result.missing_cases
