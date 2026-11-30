import logging
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.models import create_tables
from app.routes import audit, auth, clients, users, vehicles, yards
from app.templates_setup import templates

STATIC_FOLDER = Path(__file__).parent / "static"

ERROR_MESSAGES = {
    403: "You do not have permission to do that.",
    404: "The page you asked for could not be found.",
    405: "That action is not allowed.",
}

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("carsweb")

create_tables()

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.mount("/static", StaticFiles(directory=STATIC_FOLDER), name="static")

app.include_router(auth.router)
app.include_router(vehicles.router)
app.include_router(clients.router)
app.include_router(yards.router)
app.include_router(users.router)
app.include_router(audit.router)

def add_security_headers(response):
    response.headers["Content-Security-Policy"] = "default-src 'self'; frame-ancestors 'none'; form-action 'self'"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Cache-Control"] = "no-store"
    return response

@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)
    return add_security_headers(response)

def show_error(request, message, status_code):
    context = {"error_message": message}
    return templates.TemplateResponse(request, "error.html", context, status_code=status_code)


@app.exception_handler(StarletteHTTPException)
def handle_http_error(request: Request, error: StarletteHTTPException):
    if error.status_code == 401:
        return RedirectResponse("/login", status_code=303)

    message = ERROR_MESSAGES.get(error.status_code, "Something went wrong. Please try again.")
    return show_error(request, message, error.status_code)

@app.exception_handler(RequestValidationError)
def handle_bad_request(request: Request, error: RequestValidationError):
    return show_error(request, ERROR_MESSAGES[404], 404)

@app.exception_handler(Exception)
def handle_server_error(request: Request, error: Exception):
    logger.error("Unexpected error on %s %s: %s", request.method, request.url.path, type(error).__name__)
    response = show_error(request, "Something went wrong: " + str(error), 500)
    return add_security_headers(response)


@app.get("/")
def home():
    return RedirectResponse("/vehicles", status_code=303)
