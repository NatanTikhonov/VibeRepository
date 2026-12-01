-- 1. Количество записей о ценах для каждого товара
SELECT product_id, COUNT(*)
FROM prices
GROUP BY product_id
ORDER BY product_id;

-- 2. Средняя цена каждого товара (ROUND округляет до 2 знаков после запятой)
SELECT product_id, ROUND(AVG(price), 2)
FROM prices
GROUP BY product_id
ORDER BY product_id;

-- 3. Минимальная цена каждого товара
SELECT product_id, MIN(price)
FROM prices
GROUP BY product_id
ORDER BY product_id;

-- 4. Максимальная цена каждого товара
SELECT product_id, MAX(price)
FROM prices
GROUP BY product_id
ORDER BY product_id;
