# 🚀 TechGear 🛒 - Plataforma E-Commerce Híbrida (Monorepo)

**TechGear** es una solución web de comercio electrónico moderna, rápida e integrada mediante una arquitectura híbrida con **Django** en el frontend/plantillas y **FastAPI** como API RESTful conectada a **MongoDB Atlas**, con interfaz personalizada de alto contraste (*Obsidian & Cyber Emerald*).

---

## 🛠️ Arquitectura y Tecnologías

- **Backend (API REST):** [FastAPI](https://fastapi.tiangolo.com/) | Desplegado en **Vercel**
- **Frontend (Web Application):** [Django](https://www.djangoproject.com/) | Desplegado en **Vercel**
- **Base de Datos:** [MongoDB Atlas](https://www.mongodb.com/cloud/atlas) (Colecciones `usuarios`, `productos` y `pedidos`)
- **Autenticación:** Encriptación de credenciales con `Passlib` / `Bcrypt` y gestión de sesiones con control de acceso por roles (`rol`, `es_admin`).
- **Estilos y Tipografía:** Bootstrap 5.3, Bootstrap Icons, Google Fonts (`Space Grotesk` e `Inter`) y CSS personalizado.

---

## ⚙️ Características Principales

1. **Catálogo Dinámico de Productos:**
   - Consulta en tiempo real de productos desde MongoDB Atlas a través de los endpoints de FastAPI.
   - Filtrado interactivo por categorías, ordenamiento dinámico por precio/nombre y barra de búsqueda.

2. **Flujo Completo de Autenticación:**
   - Registro de usuarios con hashing seguro de contraseñas.
   - Inicio de sesión validado contra la API y recuperación de cuenta.
   - Control de permisos por rol (`cliente` y `admin`).

3. **Gestión de Pedidos y Panel de Administración (CRUD):**
   - Carrito y seguimiento de pedidos para clientes (`Mis pedidos`) con edición de cantidades y cancelación en estado pendiente.
   - Panel administrativo (`Dashboard`) exclusivo para administradores (`rol: "admin"` / `es_admin: true`) para crear, editar y eliminar productos, así como gestionar el estado de los envíos.

---

## 📋 Variables de Entorno

### Backend (`techgear_api` / Vercel)
```env
MONGODB_URI=mongodb+srv://<usuario>:<password>@<cluster>.mongodb.net/?retryWrites=true&w=majority
DB_NAME=techgear
SECRET_KEY=tu_clave_secreta_api
```

### Frontend (`techgear_web` / Vercel)
```env
API_URL=https://tu-backend-techgear.vercel.app
SECRET_KEY=tu_django_secret_key
DEBUG=False
```

---

## 🚀 Despliegue en Producción (Vercel)

El proyecto está configurado como **monorepo** con despliegues independientes en **Vercel**:
- **Backend API (`Root Directory: techgear_api`):** Documentación interactiva de endpoints disponible en `/docs` (Swagger UI).
- **Frontend Web (`Root Directory: techgear_web`):** Aplicación web principal conectada mediante la variable `API_URL`.

> ⚠️ **Orden del despliegue:** primero despliega la API y copia su URL; luego crea el proyecto del frontend y define `API_URL` con esa URL (sin `/` final). Si `API_URL` no está definida, el frontend intenta conectarse a `127.0.0.1:8001` y el catálogo y el login no funcionan en producción.
> En ambos proyectos se deben cargar las variables de entorno en *Vercel → Settings → Environment Variables* y volver a desplegar. En MongoDB Atlas, permite el acceso desde cualquier IP (`0.0.0.0/0`) en *Network Access*, porque Vercel no tiene IP fija.

### 🌐 Enlaces de Despliegue
- **Frontend (Vercel):** [https://techgear-store.vercel.app/](https://techgear-store.vercel.app/) *(reemplaza con tu dominio asignado en Vercel)*
- **Backend / API (Vercel):** [https://techgear-api.vercel.app/](https://techgear-api.vercel.app/) *(reemplaza con tu dominio asignado en Vercel)*

---

## 👨‍💻 Desarrollo Local

1. **Clonar repositorio:**
   ```bash
   git clone https://github.com/Quesadillammm/mi-tienda-tech.git
   cd mi-tienda-tech
   ```

2. **Ejecutar Backend (FastAPI en puerto 8001):**
   ```bash
   cd techgear_api
   py -m venv venv
   .\venv\Scripts\activate  # En Linux/Mac: source venv/bin/activate
   pip install -r requirements.txt
   uvicorn main:app --reload --port 8001
   ```
   *(Recuerda crear el archivo `.env` dentro de `techgear_api/` con `MONGODB_URI` y `SECRET_KEY`).*

3. **Ejecutar Frontend (Django en puerto 8000):**
   En una segunda terminal desde la raíz del proyecto:
   ```bash
   cd techgear_web
   py -m venv venv
   .\venv\Scripts\activate  # En Linux/Mac: source venv/bin/activate
   pip install -r requirements.txt
   python manage.py runserver
   ```
   *(Para desarrollo local define `DEBUG=True` en el entorno; por defecto el proyecto arranca con `DEBUG=False`. Hay un `.env.example` en cada carpeta como guía).*

---

## 📱 Diseño Responsivo
La interfaz cuenta con un diseño **100% responsivo** construido sobre **Bootstrap 5.3**, adaptado para dispositivos móviles, tablets y pantallas de escritorio.

---

## 🗂️ Estructura del Proyecto

```text
mi-tienda-tech/
├── .gitignore
├── README.md
│
├── techgear_api/               # Backend en FastAPI con MongoDB Atlas
│   ├── .env                    # Variables de entorno locales (no incluido en Git)
│   ├── .gitignore
│   ├── main.py
│   ├── requirements.txt
│   ├── seguridad.py
│   ├── vercel.json             # Configuración de despliegue serverless en Vercel
│   ├── db/
│   │   └── database.py
│   └── models/
│       ├── models.py
│       ├── orders_model.py
│       ├── product_model.py
│       └── usuario_model.py
│
└── techgear_web/               # Frontend y vistas en Django
    ├── .gitignore
    ├── asgi.py
    ├── manage.py
    ├── requirements.txt
    ├── services.py             # Consumo de endpoints FastAPI
    ├── settings.py
    ├── urls.py
    ├── vercel.json             # Configuración de despliegue en Vercel
    ├── views.py
    ├── wsgi.py
    └── Store/                  # Aplicación principal de la tienda
        ├── static/
        │   └── img/            # Imágenes PNG locales de productos
        │       ├── audifonos.png
        │       ├── camara.png
        │       ├── control.png
        │       ├── portatil.png
        │       ├── router.png
        │       ├── smartphone.png
        │       ├── smartwatch.png
        │       └── teclado.png
        └── templates/          # Plantillas HTML del sistema
            ├── base.html
            ├── catalog.html
            ├── crear_producto.html
            ├── dashboard.html
            ├── editar_producto.html
            ├── index.html
            ├── login.html
            ├── mis_pedidos.html
            ├── pedidos.html
            ├── recuperar.html
            ├── register.html
            └── techstore.html
```

---

## ✒️ Autor
- **Andrés Camilo Córdoba Ramírez** — [@Quesadillammm](https://github.com/Quesadillammm)