from os import getenv
from dotenv import load_dotenv
from mssql_python import connect

load_dotenv()

def get_connection():
    connection_string = getenv("SQL_CONNECTION_STRING")

    if connection_string is None:
        raise ValueError("SQL Connection string is not configred.")

    return connect(connection_string)