-- seed_products.sql
-- Run with for example: psql -U postgres -d mini_amazon -f seed_products.sql
--

BEGIN;

INSERT INTO products (product_code, name, price, stock, is_active)
VALUES
  ('P1001', 'Wireless Mouse',        19.99,  50, TRUE),
  ('P1002', 'Mechanical Keyboard',   79.99,  25, TRUE),
  ('P1003', 'USB-C Cable 1m',         8.49, 200, TRUE),
  ('P1004', '27-inch Monitor',      199.00,  15, TRUE),
  ('P1005', 'Laptop Stand',          24.90,  40, TRUE),
  ('P1006', 'Noise-Cancel Headphones',129.99, 12, TRUE),
  ('P1007', 'Webcam 1080p',          39.99,  30, TRUE),
  ('P1008', 'Portable SSD 1TB',     109.50,  18, TRUE)
ON CONFLICT (product_code) DO NOTHING;

COMMIT;
