import math
import os
from html import escape

import psycopg
from flask import Flask, jsonify

app = Flask(__name__)


def connect_db():
    return psycopg.connect(
        host=os.environ["POSTGRES_HOST"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        connect_timeout=5,
    )


def get_tools():
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tools (
                id SERIAL PRIMARY KEY,
                name TEXT UNIQUE NOT NULL,
                category TEXT NOT NULL
            )
        """)
        tools = [
            ("Nmap", "Escaneo de redes"),
            ("Wireshark", "Analisis de trafico"),
            ("Trivy", "Vulnerabilidades"),
            ("Ruff", "Analisis de codigo"),
            ("Docker", "Contenedores"),
        ]
        for name, category in tools:
            conn.execute(
                """INSERT INTO tools (name, category)
                VALUES (%s, %s)
                ON CONFLICT (name) DO NOTHING""",
                (name, category),
            )
        return conn.execute(
            "SELECT name, category FROM tools ORDER BY id"
        ).fetchall()


@app.get("/")
def index():
    rows = "".join(
        f"<tr><td>{escape(name)}</td>"
        f"<td>{escape(category)}</td></tr>"
        for name, category in get_tools()
    )

    return f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <title>CyberTools</title>
        <meta charset="UTF-8">
        <style>
        body {{
            background:#052e16;color:#e2e8f0;
            font-family:Arial;max-width:900px;
            margin:60px auto;padding:20px;
        }}
        h1 {{color:#38bdf8;font-size:48px;}}
        table {{
            width:100%;border-collapse:collapse;
            background:#14532d;
        }}
        td,th {{
            padding:18px;text-align:left;
            border-bottom:1px solid #334155;
        }}
        .status {{color:#4ade80;}}
        </style>
    </head>
    <body>
        <h1>CyberTools</h1>
        <h2>Daniel Aranda - ASIR</h2>
        <p>Version 2.0 - CI-CD</p>
        <p class="status">PostgreSQL conectado</p>
        <table>
            <tr><th>Herramienta</th><th>Categoria</th></tr>
            {rows}
        </table>
        <p>Docker | Caddy | GitHub Actions | PostgreSQL</p>
    </body>
    </html>
    """


@app.get("/health")
def health():
    try:
        with connect_db() as conn:
            conn.execute("SELECT 1").fetchone()
        return jsonify(status="ok", database="ok"), 200
    except (psycopg.Error, KeyError):
        return jsonify(status="error", database="down"), 503


@app.get("/api/tools")
def api_tools():
    return jsonify([
        {"name": name, "category": category}
        for name, category in get_tools()
    ])
