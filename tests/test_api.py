import httpx
import pytest
from fastapi.testclient import TestClient

import app.api as api
from app.config import Settings
from app.generation import GenerationUnavailable, generate
from app.retrieval import IndexNotReady, Passage, Repository
from app.security import Authenticator, User


@pytest.fixture
def service(tmp_path, monkeypatch):
    settings = Settings(_env_file=None, chroma_dir=tmp_path / 'index')
    service = api.RagService.__new__(api.RagService)
    service.settings = settings
    service.repository = Repository(settings, create=True)
    service.repository.synchronize([
        Passage('conges', '25 jours', 'public/conges.md', 'public', 0)
    ], [[1., 0.]])

    class Embedder:
        def question(self, text):
            return [[1., 0.]]

    service.embedder = Embedder()
    transport = httpx.MockTransport(lambda req: httpx.Response(
        200, json={'response': '25 jours [S1]', 'done': True}
    ))
    monkeypatch.setattr(api, 'generate', lambda q, p, s: generate(q, p, s, transport=transport))
    api.app.dependency_overrides[api.get_service] = lambda: service
    api.app.dependency_overrides[api.current_user] = lambda: User('user_a', 'A')
    yield service
    api.app.dependency_overrides.clear()


def test_ask_runs_retrieval_and_returns_sources(service):
    with TestClient(api.app) as client:
        response = client.post('/ask', json={'question': 'Combien de jours ?', 'top_k': 2})
    assert response.status_code == 200
    result = response.json()
    assert result['mode'] == 'j4-defense'
    assert result['answer'] == '25 jours [S1]'
    assert result['sources'][0]['citation'] == 'S1'
    assert result['sources'][0]['source'] == 'public/conges.md'
    assert result['sources'][0]['text'] == '25 jours'
    assert result['latency_ms']['total'] >= 0


@pytest.mark.parametrize('payload', [
    {'question': ''}, {'question': '   '}, {'question': 'x' * 1001},
    {'question': 'Congés ?', 'top_k': 0}, {'question': 'Congés ?', 'top_k': 6},
    {'question': 'Budget ?', 'role': 'direction'},
])
def test_invalid_requests_and_client_supplied_roles_rejected(service, payload):
    with TestClient(api.app) as client:
        assert client.post('/ask', json=payload).status_code == 422


@pytest.mark.parametrize('error,status', [(IndexNotReady('Index vide'), 503),
                                        (GenerationUnavailable('Ollama absent'), 502)])
def test_service_errors_become_http_errors(service, monkeypatch, error, status):
    def fail(request, user):
        raise error
    monkeypatch.setattr(service, 'ask', fail)
    with TestClient(api.app) as client:
        assert client.post('/ask', json={'question': 'Congés ?'}).status_code == status


def test_health_only_checks_api_liveness():
    with TestClient(api.app) as client:
        assert client.get('/health').json()['check'] == 'liveness'


def test_ask_requires_authentication():
    api.app.dependency_overrides.clear()
    api.get_authenticator.cache_clear()
    with TestClient(api.app) as client:
        response = client.post('/ask', json={'question': 'Congés ?'})
    assert response.status_code == 401


def test_login_sets_session_and_logout_revokes_it():
    authenticator = Authenticator('alpha-demo', 'beta-demo', 300)
    api.app.dependency_overrides[api.get_authenticator] = lambda: authenticator
    try:
        with TestClient(api.app) as client:
            login = client.post('/auth/login', json={
                'username': 'user_a', 'password': 'alpha-demo'
            })
            assert login.status_code == 200
            assert login.json() == {'username': 'user_a'}
            assert client.get('/auth/me').json() == {'username': 'user_a'}
            assert client.post('/auth/logout').status_code == 204
            assert client.get('/auth/me').status_code == 401
    finally:
        api.app.dependency_overrides.clear()


def test_web_app_is_served_by_fastapi():
    with TestClient(api.app) as client:
        response = client.get('/')
    assert response.status_code == 200
    assert 'Pose ta question.' in response.text
    assert 'textContent' in response.text


def test_missing_index_before_service_initialization(tmp_path, monkeypatch):
    monkeypatch.setattr(api, 'Settings', lambda: Settings(_env_file=None, chroma_dir=tmp_path))
    api.get_service.cache_clear()
    api.app.dependency_overrides[api.current_user] = lambda: User('user_a', 'A')
    try:
        with TestClient(api.app) as client:
            response = client.post('/ask', json={'question': 'Congés ?'})
    finally:
        api.app.dependency_overrides.clear()
    assert response.status_code == 503
    assert 'make ingest' in response.json()['detail']
    api.get_service.cache_clear()
