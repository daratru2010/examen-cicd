from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return """
    <html>
    <head><title>ASIR CI/CD</title></head>
    <body style="background:#111827;color:white;font-family:Arial;
    text-align:center;padding:80px">
    <h1>Daniel Aranda - ASIR</h1>
    <h2>Pipeline CI/CD - MORIA</h2>
    <p>Version 1.0 - Despliegue manual</p>
    </body>
    </html>
    """


@app.get("/health")
def health():
    return jsonify(status="ok"), 200
