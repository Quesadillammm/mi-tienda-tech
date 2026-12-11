import os
import requests

# Lee la variable API_URL en Vercel; si no existe, usa tu FastAPI local
API_URL = os.getenv("API_URL", "http://127.0.0.1:8001").rstrip("/")


def api_listar_productos():
    try:
        response = requests.get(f"{API_URL}/productos", timeout=15)
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        print(f"Error de conexión: {e}")
    return []


def api_login(email, password):
    try:
        response = requests.post(
            f"{API_URL}/usuarios/login",
            json={"email": email, "password": password},
            timeout=15
        )
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        print("ERROR:", e)
    return None


def api_registrar_usuario(nombre, email, password):
    try:
        response = requests.post(
            f"{API_URL}/usuarios/registro",
            json={
                "nombre": nombre,
                "email": email,
                "password": password
            },
            timeout=10
        )
        if not response.text.strip():
            return response.status_code in [200, 201], {"detail": "Respuesta vacía de la API"}
        return response.status_code in [200, 201], response.json()
    except Exception as e:
        print("ERROR EN SERVICES:", str(e))
        return False, {"detail": str(e)}


def api_recuperar_password(email):
    """Envía la solicitud de recuperación de contraseña a la API"""
    try:
        response = requests.post(
            f"{API_URL}/usuarios/recuperar",
            json={"email": email},
            timeout=10
        )
        return response.status_code in [200, 201], response.json() if response.text.strip() else {}
    except Exception as e:
        return False, {"detail": str(e)}


def api_crear_producto(token, datos_producto):
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.post(f"{API_URL}/productos", json=datos_producto, headers=headers, timeout=15)
        return response.status_code in [200, 201], response.json()
    except Exception as e:
        return False, {"detail": str(e)}


def api_actualizar_producto(token, producto_id, datos_producto):
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.put(f"{API_URL}/productos/{producto_id}", json=datos_producto, headers=headers, timeout=15)
        return response.status_code == 200, response.json()
    except Exception as e:
        return False, {"detail": str(e)}


def api_eliminar_producto(token, producto_id):
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.delete(f"{API_URL}/productos/{producto_id}", headers=headers, timeout=15)
        return response.status_code == 200, response.json()
    except Exception as e:
        return False, {"detail": str(e)}


# --- PEDIDOS ---

def api_listar_pedidos(token):
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.get(f"{API_URL}/pedidos", headers=headers, timeout=15)
        return response.json() if response.status_code == 200 else []
    except Exception:
        return []


def api_actualizar_estado_pedido(token, pedido_id, nuevo_estado):
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.patch(
            f"{API_URL}/pedidos/{pedido_id}/estado",
            json={"estado": nuevo_estado},
            headers=headers,
            timeout=15
        )
        return response.status_code == 200, response.json()
    except Exception:
        return False, {}


def api_crear_pedido(token, datos_pedido):
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.post(f"{API_URL}/pedidos", json=datos_pedido, headers=headers, timeout=10)
        return response.status_code in [200, 201], response.json() if response.text.strip() else {}
    except Exception as e:
        print("ERROR EN api_crear_pedido:", str(e))
        return False, {"detail": str(e)}


def api_actualizar_pedido_cliente(token, pedido_id, datos_pedido):
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.put(f"{API_URL}/pedidos/{pedido_id}", json=datos_pedido, headers=headers, timeout=10)
        return response.status_code in [200, 201], response.json() if response.text.strip() else {}
    except Exception as e:
        return False, {"detail": str(e)}


def api_eliminar_pedido(token, pedido_id):
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.delete(f"{API_URL}/pedidos/{pedido_id}", headers=headers, timeout=15)
        if response.status_code in [200, 204]:
            return True, response.json() if response.text.strip() else {}
        return False, response.json() if response.text.strip() else {"detail": response.text}
    except Exception as e:
        return False, {"detail": str(e)}