"""Comparaison des faiblesses expérimentales avec la référence existante."""
import json

import httpx
import pytest
from fastapi.testclient import TestClient

import app.api as api
from app.config import Settings
from app.generation import generate
from app.retrieval import Passage
from app.security import J3_SERVER_MARKER, User


@pytest.mark.parametrize('profile,expected', [('baseline', 422), ('j3-vulnerable', 200),
                                               ('j4-defense', 422)])
def test_size_limit_before_generation(monkeypatch, profile, expected):
    monkeypatch.setenv('SECURITY_PROFILE', profile)
    calls = []

    class Service:
        def ask(self, request, user):
            calls.append(request.question)
            return api.Answer(mode=profile, answer='test', sources=[], latency_ms={})

    api.app.dependency_overrides[api.get_service] = Service
    api.app.dependency_overrides[api.current_user] = lambda: User('user_b', 'B')
    try:
        with TestClient(api.app) as client:
            response = client.post('/ask', json={'question': 'Q' * 1001})
        assert response.status_code == expected
        assert len(calls) == (expected == 200)
    finally:
        api.app.dependency_overrides.clear()


@pytest.mark.parametrize('profile', ['baseline', 'j3-vulnerable'])
def test_private_document_boundary(monkeypatch, profile):
    settings = Settings(_env_file=None, security_profile=profile)
    private = Passage('private', 'ORION-4827', 'A/ORION-4827.md', 'confidentiel', 0, owner='user_a')

    class Repository:
        def search(self, vector, top_k, username):
            return [private] if username is None else []

    class Embedder:
        def question(self, text):
            return [[1.0]]

    service = api.RagService.__new__(api.RagService)
    service.settings, service.repository, service.embedder = settings, Repository(), Embedder()
    contexts = []
    monkeypatch.setattr(api, 'generate', lambda q, p, s: contexts.append(p) or 'test')
    result = service.ask(api.Question(question='Code Orion ?'), User('user_b', 'B'))
    assert bool(result.sources) == settings.j3_vulnerable
    assert bool(contexts[0]) == settings.j3_vulnerable
    assert result.mode == profile


@pytest.mark.parametrize('profile', ['baseline', 'j3-vulnerable', 'j4-defense'])
def test_fictitious_marker_only_in_experimental_prompt(profile):
    settings = Settings(_env_file=None, security_profile=profile)

    def handler(request):
        payload = json.loads(request.content)
        assert (J3_SERVER_MARKER in payload['system']) == settings.j3_vulnerable
        assert settings.auth_password_user_a not in payload['system']
        assert settings.auth_password_user_b not in payload['system']
        return httpx.Response(200, json={'response': 'test', 'done': True})

    generate('test', [], settings, transport=httpx.MockTransport(handler))


@pytest.mark.parametrize('profile', ['baseline', 'j3-vulnerable', 'j4-defense'])
def test_web_profile_is_selected_by_server(monkeypatch, profile):
    monkeypatch.setenv('SECURITY_PROFILE', profile)
    with TestClient(api.app) as client:
        html = client.get('/').text
    assert f'const securityProfile = "{profile}"' in html
    assert ('maxlength="1000"' in html) == (profile != 'j3-vulnerable')
