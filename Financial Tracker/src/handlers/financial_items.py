from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class FinancialItemsHandler:
    def __init__(self, database):
        self.db = database
    
    def get_all_items(self):
        """Retrieve all financial tracker items."""
        try:
            query = """
            SELECT id, name, price, created_at 
            FROM financial_items 
            ORDER BY created_at DESC
            """
            
            rows = self.db.execute_query(query, fetch=True)
            
            items = []
            for row in rows:
                items.append({
                    'id': row['id'],
                    'name': row['name'],
                    'price': float(row['price']),
                    'created_at': row['created_at'].isoformat() + 'Z'
                })
            
            return items
            
        except Exception as e:
            logger.error(f"Error retrieving all items: {str(e)}")
            raise
    
    def create_item(self, name, price):
        """Add a new financial item to the tracker."""
        try:
            query = """
            INSERT INTO financial_items (name, price, created_at) 
            VALUES (%s, %s, %s) 
            RETURNING id, name, price, created_at
            """
            
            created_at = datetime.utcnow()
            params = (name, price, created_at)
            
            row = self.db.execute_query(query, params, fetch=True)
            
            return {
                'id': row['id'],
                'name': row['name'],
                'price': float(row['price']),
                'created_at': row['created_at'].isoformat() + 'Z'
            }
            
        except Exception as e:
            logger.error(f"Error creating item: {str(e)}")
            raise
