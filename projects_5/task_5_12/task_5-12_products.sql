-- 1. Количество товаров в каждой категории
SELECT category, COUNT(*)
FROM products
GROUP BY category;

-- 2. Количество товаров в каждой категории, по убыванию количества
SELECT category, COUNT(*)
FROM products
GROUP BY category
ORDER BY COUNT(*) DESC;
