import sqlite3
from flask import Flask, jsonify, request, g, abort

app = Flask(__name__)
DATABASE = 'todos.db'

def get_db():
    """
    Opens a new database connection if there is none yet for the
    current application context.
    """
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        # This allows accessing columns by name
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    """Closes the database at the end of the request."""
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db():
    """
    Initializes the database by creating the necessary table.
    This function should be run from the command line once before
    starting the server for the first time: `python -c 'from app_persistent import init_db; init_db()'`
    """
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()

@app.route('/')
def index():
    return "Welcome"

@app.route('/todos', methods=['GET'])
def get_todos_returns_seeded_item():
    conn = get_db()
    try:
        todos = conn.execute(f'''
            SELECT *
            FROM todos
            ORDER BY id ASC''').fetchall()
    except Exception as ex:
        abort(503, 'Could not connect to database')
    return jsonify([dict(row) for row in todos])

@app.route('/todos', methods=['POST'])
def create_todo():
    data = request.get_json()
    conn = get_db()
    cursor = conn.cursor()
    try:
        conn.execute(f'''
            INSERT INTO todos (task, done)
            VALUES (?, ?)''', (data['task'], 0))
        conn.commit()
    except Exception as ex:
        abort(503, 'Could not connect to database')
    inserted = {'id': cursor.lastrowid, 'task': data['task'], 'done': 0}
    return jsonify(inserted), 201
