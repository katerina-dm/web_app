from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI(title="Мое первое веб приложение")

@app.get("/")
def home():
    return "Hello world"

@app.get("/hello")
def html_hello():
    html = """
    <html>
        <head></head>
        <body style=" background-color: red;">
            <h1> Hello World </h1>
            <p> Первая страница </p>
             <a href="http://localhost:8000/file">На страницу file</a>
        </body>
    </html>
            """
    return HTMLResponse(content=html)

@app.get("/file")
def from_file():
    with open("templates/index.html", "r", encoding="utf-8") as fl:
        content = fl.read()
        return HTMLResponse(content=content)

if  __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)