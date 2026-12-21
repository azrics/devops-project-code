from contextlib import contextmanager
import psycopg
from psycopg.rows import dict_row


class Database:
    def __init__(self, dbname, user, password, host="127.0.0.1", port=5433):
        self.dbname = dbname
        self.user = user
        self.password = password
        self.host = host
        self.port = port
        self.conn = None

    def connect(self):
        """Establishes a connection if one does not exist or is closed."""
        if self.conn is None or self.conn.closed:
            self.conn = psycopg.connect(
                dbname=self.dbname,
                user=self.user,
                password=self.password,
                host=self.host,
                port=self.port,
            )
        return self.conn

    @contextmanager
    def get_cursor(self, dictionary=True):
        """
        Custom cursor context manager.
        - dictionary=True returns rows as dicts (e.g., row['email']) instead of tuples.
        - Automatically commits on exit, or rolls back on exception.
        """
        conn = self.connect()
        row_factory = dict_row if dictionary else None

        with conn.cursor(row_factory=row_factory) as cur:
            try:
                yield cur
                conn.commit()
            except Exception as e:
                conn.rollback()
                raise e

    def close(self):
        """Closes the underlying database connection."""
        if self.conn and not self.conn.closed:
            self.conn.close()