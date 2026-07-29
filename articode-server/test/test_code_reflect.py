import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


@pytest.mark.asyncio
async def test_code_reflect_endpoint():
    from src.api.code_reflect import code_reflect_endpoint, CodeReflectRequest
    request = CodeReflectRequest(code="def add(a, b): return a + b", language="python")
    result = await code_reflect_endpoint(request)
    assert result.documentation
