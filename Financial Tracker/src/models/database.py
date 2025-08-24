import psycopg2
import psycopg2.extras
import os
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class Database:
    def __init__(self):
        self.connection_params = {
            'host': os.environ.get('DB_HOST', 'localhost'),
            'port': os.environ.get('DB_PORT', '5432'),
            'database': os.environ.get('DB_NAME', 'financial_tracker'),
            'user': os.environ.get('DB_USER', 'postgres'),
            'password': os.environ.get('DB_PASSWORD', 'postgres')
        }
        self._ensure_table_exists()
    
    def get_connection(self):
        """Get a database connection."""
        try:
            conn = psycopg2.connect(**self.connection_params)
            return conn
        except Exception as e:
            logger.error(f"Error connecting to database: {str(e)}")
            raise
    
    def _ensure_table_exists(self):
        """Create the financial_items table if it doesn't exist."""
        create_table_query = """
        CREATE TABLE IF NOT EXISTS financial_items (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            price DECIMAL(10,2) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        
        try:
            with self.get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(create_table_query)
                    conn.commit()
                    logger.info("Database table ensured to exist")
        except Exception as e:
            logger.error(f"Error ensuring table exists: {str(e)}")
            raise
    
    def execute_query(self, query, params=None, fetch=False):
        """Execute a database query."""
        try:
            with self.get_connection() as conn:
                with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cursor:
                    cursor.execute(query, params)
                    
                    if fetch:
                        if 'SELECT' in query.upper():
                            return cursor.fetchall()
                        else:
                            return cursor.fetchone()
                    
                    conn.commit()
                    return True
                    
        except Exception as e:
            logger.error(f"Error executing query: {str(e)}")
            raise
