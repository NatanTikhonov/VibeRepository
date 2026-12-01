-- 1. Проверяем, какие цены изменятся (тот же WHERE, что в UPDATE)
SELECT *
FROM prices
WHERE product_id <= 5 AND price < 10000;

-- 2. Увеличиваем на 5% цены товаров с product_id не больше 5 и ценой меньше 10000
UPDATE prices
SET price = price * 1.05
WHERE product_id <= 5 AND price < 10000;
