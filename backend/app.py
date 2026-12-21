import os, time
import psycopg2
from flask import Flask, jsonify, request

app = Flask(__name__)

def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        dbname=os.getenv("DB_NAME", "postgres"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "secret123"),
    )

def init_db():
    for _ in range(20):
        try:
            conn = get_conn()
            cur = conn.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS tasks (id SERIAL PRIMARY KEY, title TEXT NOT NULL, done BOOLEAN DEFAULT FALSE)")
            conn.commit()
            conn.close()
            return
        except Exception:
            time.sleep(2)

init_db()

@app.get("/api/tasks")
def list_tasks():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, title, done FROM tasks ORDER BY id")
    rows = [{"id": r[0], "title": r[1], "done": r[2]} for r in cur.fetchall()]
    conn.close()
    return jsonify(rows)

@app.post("/api/tasks")
def add_task():
    title = request.get_json().get("title", "").strip()
    if not title:
        return jsonify({"error": "title required"}), 400
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO tasks (title) VALUES (%s)", (title,))
    conn.commit()
    conn.close()
    return jsonify({"ok": True}), 201

@app.put("/api/tasks/<int:task_id>")
def toggle_task(task_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE tasks SET done = NOT done WHERE id = %s", (task_id,))
    conn.commit()
    conn.close()
    return jsonify({"ok": True})

@app.delete("/api/tasks/<int:task_id>")
def delete_task(task_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    conn.commit()
    conn.close()
    return jsonify({"ok": True})
