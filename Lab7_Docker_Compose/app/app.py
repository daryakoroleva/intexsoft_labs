import os
from datetime import datetime

import psycopg2
from flask import Flask, jsonify, request
from psycopg2.extras import RealDictCursor

app = Flask(__name__)


def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("POSTGRES_DB", "edms"),
        user=os.getenv("POSTGRES_USER", "edms_user"),
        password=os.getenv("POSTGRES_PASSWORD", "edms_pass"),
        cursor_factory=RealDictCursor,
    )


def init_db():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS documents (
                    id SERIAL PRIMARY KEY,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'draft',
                    created_at TIMESTAMP NOT NULL DEFAULT NOW()
                );
                """
            )
            conn.commit()


@app.get("/health")
def health():
    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1 AS ok")
                cur.fetchone()
        return jsonify({"status": "ok"})
    except Exception as exc:  # noqa: BLE001
        return jsonify({"status": "error", "detail": str(exc)}), 500


@app.post("/documents")
def create_document():
    data = request.get_json(force=True)
    title = (data.get("title") or "").strip()
    author = (data.get("author") or "").strip()
    if not title or not author:
        return jsonify({"error": "title and author are required"}), 400
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO documents (title, author, status) VALUES (%s, %s, %s) RETURNING *",
                (title, author, "registered"),
            )
            doc = cur.fetchone()
            conn.commit()
    return jsonify(doc), 201


@app.patch("/documents/<int:doc_id>/status")
def update_status(doc_id: int):
    data = request.get_json(force=True)
    status = (data.get("status") or "").strip()
    allowed = {"registered", "in_review", "approved", "rejected"}
    if status not in allowed:
        return jsonify({"error": f"status must be one of {sorted(allowed)}"}), 400
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("UPDATE documents SET status=%s WHERE id=%s RETURNING *", (status, doc_id))
            doc = cur.fetchone()
            conn.commit()
    if not doc:
        return jsonify({"error": "document not found"}), 404
    return jsonify(doc)


@app.get("/documents")
def list_documents():
    query = (request.args.get("q") or "").strip()
    with get_conn() as conn:
        with conn.cursor() as cur:
            if query:
                cur.execute(
                    "SELECT * FROM documents WHERE title ILIKE %s ORDER BY id DESC",
                    (f"%{query}%",),
                )
            else:
                cur.execute("SELECT * FROM documents ORDER BY id DESC")
            docs = cur.fetchall()
    return jsonify(docs)


@app.get("/documents/<int:doc_id>")
def get_document(doc_id: int):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM documents WHERE id=%s", (doc_id,))
            doc = cur.fetchone()
    if not doc:
        return jsonify({"error": "document not found"}), 404
    return jsonify(doc)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
