-- Create the financial_items table
CREATE TABLE IF NOT EXISTS financial_items (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert some sample data for testing
INSERT INTO financial_items (name, price) VALUES 
    ('Coffee', 4.50),
    ('Lunch', 12.99),
    ('Grocery Shopping', 45.67);
