## @file test_app.py
#  @brief Pruebas unitarias del servicio de ejemplo (etapa Test del pipeline).
#  @author Martina Norambuena

from app import crear_app, generar_saludo


def test_generar_saludo():
    """La función normaliza el nombre y construye el mensaje esperado."""
    assert generar_saludo("martina") == "Hola, Martina!"


def test_generar_saludo_vacio():
    """Un nombre vacío produce un saludo sin texto adicional."""
    assert generar_saludo("   ") == "Hola, !"


def test_index():
    """La ruta raíz responde 200 y contiene el título del servicio."""
    client = crear_app().test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Documentaci" in response.data


def test_saludo_con_nombre():
    """El endpoint /saludo devuelve el mensaje y el nombre recibidos."""
    client = crear_app().test_client()
    response = client.get("/saludo?nombre=Martina")
    assert response.status_code == 200
    assert response.get_json()["mensaje"] == "Hola, Martina!"
    assert response.get_json()["nombre"] == "Martina"


def test_saludo_por_defecto():
    """Sin parámetro nombre, el endpoint usa 'Mundo'."""
    client = crear_app().test_client()
    response = client.get("/saludo")
    assert response.get_json()["nombre"] == "Mundo"


def test_health():
    """El endpoint /health informa que el servicio está operativo."""
    client = crear_app().test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"
