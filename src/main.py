from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.utils import get_openapi

from src.core.middleware import LoggingMiddleware
from src.locations.router import router as location_router
from src.auth.router import router as auth_router


# --- Создаём приложение ---
app = FastAPI(title="GeoApp")

# --- Подключаем middleware ---
app.add_middleware(LoggingMiddleware)

# --- Подключаем роутеры ---
app.include_router(location_router)
app.include_router(auth_router)

# --- Подключаем статику ---
app.mount("/static", StaticFiles(directory="static"), name="static")

# --- Корневой эндпоинт ---
@app.get("/")
def root():
    return {"message": "Hello from GeoApp"}


# --- HTML-страничка логина ---
@app.get("/auth/ui", response_class=HTMLResponse)
def auth_ui():
    return HTMLResponse("""
    <!doctype html>
    <html>
      <body>
        <h3>Login to get token and open Swagger</h3>
        <form id="f">
          <input name="username" placeholder="username"/><br/>
          <input name="password" placeholder="password" type="password"/><br/>
          <button type="submit">Login</button>
        </form>
        <script>
        document.getElementById('f').onsubmit = async (e) => {
          e.preventDefault();
          const fd = new FormData(e.target);
          const params = new URLSearchParams();
          params.append('username', fd.get('username'));
          params.append('password', fd.get('password'));
          const res = await fetch('/auth/login', {
            method: 'POST',
            body: params,
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
          });
          const data = await res.json();
          const token = data.access_token;
          localStorage.setItem('fastapi_token', 'Bearer ' + token);
          window.location.href = '/docs';
        };
        </script>
      </body>
    </html>
    """)


# --- Кастомное OpenAPI ---
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="GeoApp",
        version="1.0.0",
        description="Simple Geo API with JWT auth",
        routes=app.routes,
    )
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi
