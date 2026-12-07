import json
import pyodbc
from sentence_transformers import SentenceTransformer

# Change SERVER if your instance name is different
SERVER = r".\SQLEXPRESS"
DATABASE = "VectorDemo"

# Windows login. If you use a SQL login, replace Trusted_Connection=yes
# with UID=your_user;PWD=your_password;
CONN_STR = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

# One model, used by both load_data.py and search.py
# model = SentenceTransformer("multi-qa-MiniLM-L6-cos-v1")
model = SentenceTransformer("all-MiniLM-L6-v2")


def get_connection():
    return pyodbc.connect(CONN_STR)


def embed(text):
    """Turn text into a JSON string like '[0.12, -0.03, ...]' that SQL Server can cast to VECTOR."""
    return json.dumps(model.encode(text).tolist())
