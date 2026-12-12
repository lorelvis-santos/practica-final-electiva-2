from app import response_for


def test_homepage_returns_hello_world():
    status, content_type, body = response_for("/")

    assert status == 200
    assert content_type == "text/html; charset=utf-8"
    assert "¡Hola, Mundo!" in body.decode("utf-8")


def test_health_route_returns_ok():
    status, content_type, body = response_for("/health")

    assert status == 200
    assert content_type == "text/plain; charset=utf-8"
    assert body == b"OK"


def test_unknown_route_returns_not_found():
    status, content_type, body = response_for("/no-existe")

    assert status == 404
    assert content_type == "text/plain; charset=utf-8"
    assert body == b"Recurso no encontrado"
