-- 1. Проверяем, какие цены изменятся (тот же WHERE, что в UPDATE)
SELECT *
FROM prices
WHERE price < 1000;

-- 2. Увеличиваем на 10% все цены меньше 1000
UPDATE prices
SET price = price * 1.1
WHERE price < 1000;
