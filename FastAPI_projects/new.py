# from fastapi import FastAPI,Request
# import uvicorn
# from fastapi.templating import Jinja2Templates

# app =FastAPI()
# templates=Jinja2Templates(directory="templates")

# @app.get("/")
# def read_root(request: Request):
#     # return {"hello FastAPI"}
#     return templates.TemplateResponse(request=request,name="index.html",context={})

# @app.get("/first_root")
# def first_root(request: Request):
#     return templates.TemplateResponse(request=request, name="login.html", context={})

# @app.get("/reg")
# def reg(request:Request):
#     return templates.TemplateResponse(request=request,name="reg.html", context={})

#     # return "this is second endpoint macha"


# if __name__ == "__main__":
#     uvicorn.run("new:app", host="127.0.0.1", port=8000, reload=True)


from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
import mysql.connector
from passlib.context import CryptContext
import uvicorn

app = FastAPI()
app.add_middleware(SessionMiddleware, secret_key="your_secret_key_here")
templates = Jinja2Templates(directory="templates")
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# --- MySQL connection ---
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # your MySQL username
        password="Admin@68",  # your MySQL password
        database="myapp"
    )

# --- Home page ---
@app.get("/")
def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html", context={})

# --- Login page (GET shows form, POST handles login) ---
@app.get("/first_root")
def first_root(request: Request):
    return templates.TemplateResponse(request=request, name="login.html", context={})

@app.post("/first_root")
def login(request: Request, email: str = Form(...), password: str = Form(...)):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()

    if not user or not pwd_context.verify(password, user["password"]):
        return templates.TemplateResponse(
            request=request, name="login.html", context={"error": "Invalid email or password"}
        )

    request.session["user_id"] = user["id"]
    request.session["fullname"] = user["fullname"]
    return RedirectResponse(url="/", status_code=303)

# --- Registration page (GET shows form, POST handles signup) ---
@app.get("/reg")
def reg(request: Request):
    return templates.TemplateResponse(request=request, name="reg.html", context={})

@app.post("/reg")
def register(
    request: Request,
    fullname: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    confirm_password: str = Form(...)
):
    if password != confirm_password:
        return templates.TemplateResponse(
            request=request, name="reg.html", context={"error": "Passwords do not match"}
        )

    hashed_password = pwd_context.hash(password)

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (fullname, email, password) VALUES (%s, %s, %s)",
            (fullname, email, hashed_password)
        )
        conn.commit()
    except mysql.connector.IntegrityError:
        return templates.TemplateResponse(
            request=request, name="reg.html", context={"error": "Email already registered"}
        )
    finally:
        cursor.close()
        conn.close()

    return RedirectResponse(url="/first_root", status_code=303)


if __name__ == "__main__":
    uvicorn.run("new:app", host="127.0.0.1", port=8000, reload=True)