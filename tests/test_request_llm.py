import pytest
from unittest.mock import patch, Mock
from llm_client import LLMClient


# Тест 1: модель возвращает непустой ответ (реальный запрос)
def test_ask_returns_non_empty():
    client = LLMClient()
    result = client.ask("Say just the word: hello")
    assert isinstance(result, str)
    assert len(result) > 0


# Тест 2: неверный ключ → ошибка (mock, без реального запроса)
def test_invalid_api_key_raises_error():
    client = LLMClient(api_key="invalid-key")

    mock_response = Mock()
    mock_response.raise_for_status.side_effect = Exception("401 Unauthorized")

    with patch("requests.post", return_value=mock_response):
        with pytest.raises(Exception, match="401"):
            client.ask("Hello")


#   Тест 3: API недоступен → ошибка (mock)
def test_api_unavailable_raises_error():
    client = LLMClient()

    with patch("requests.post", side_effect=ConnectionError("API unavailable")):
        with pytest.raises(ConnectionError):
            client.ask("Hello")