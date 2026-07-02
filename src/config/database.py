import pyodbc
from config.settings import DB_CONNECTION_STRING


_conn = None

def get_conn():
  global _conn

  try:
    if _conn is not None:
      _conn.cursor().execute("SELECT 1")
  except (pyodbc.Error, Exception):
    _conn = None

  if _conn is None:
    _conn = pyodbc.connect(DB_CONNECTION_STRING)

  return _conn
  
