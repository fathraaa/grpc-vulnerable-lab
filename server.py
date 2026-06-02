import grpc
from concurrent import futures
import sqlite3
import logging

import auth_pb2
import auth_pb2_grpc

class AuthServiceServicer(auth_pb2_grpc.AuthServiceServicer):
    def __init__(self, db_conn):
        self.db_conn = db_conn

    def Login(self, request, context):
        cursor = self.db_conn.cursor()
        
        # VULNERABLE SQL QUERY
        query = f"SELECT * FROM users WHERE username='{request.username}' AND password='{request.password}'"
        
        logging.info(f"Executing query: {query}")
        
        try:
            cursor.execute(query)
            user = cursor.fetchone()
            
            if user:
                return auth_pb2.LoginReply(success=True, message=f"Welcome back, {user[1]}!")
            else:
                return auth_pb2.LoginReply(success=False, message="Invalid credentials.")
        except Exception as e:
            logging.error(f"Database error: {e}")
            # Returning the database error helps the attacker verify the vulnerability
            return auth_pb2.LoginReply(success=False, message=f"Database error: {e}")

def serve():
    # Setup in-memory database
    conn = sqlite3.connect(':memory:', check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    cursor.execute("INSERT INTO users (username, password) VALUES ('admin', 'password123')")
    conn.commit()
    logging.info("Database initialized with dummy admin user.")

    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=100),
        options=[
            ('grpc.keepalive_time_ms', 10000),
            ('grpc.keepalive_timeout_ms', 5000),
            ('grpc.keepalive_permit_without_calls', 1),
            ('grpc.http2.max_pings_without_data', 0),
            ('grpc.http2.min_time_between_pings_ms', 10000),
            ('grpc.http2.min_ping_interval_without_data_ms',  5000),
        ]
    )
    auth_pb2_grpc.add_AuthServiceServicer_to_server(AuthServiceServicer(conn), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    logging.info("Server started on port 50051")
    server.wait_for_termination()

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    serve()
