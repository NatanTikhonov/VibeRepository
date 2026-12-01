-- 1. Все товары
SELECT *
FROM products;

-- 2. Только название и категория всех товаров
SELECT name, category
FROM products;

-- 3. Уникальные категории товаров
SELECT DISTINCT category
FROM products;

-- 4. Все товары по названию в алфавитном порядке
SELECT *
FROM products
ORDER BY name;

-- 5. Все товары по названию в обратном алфавитном порядке
SELECT *
FROM products
ORDER BY name DESC;

-- 6. Первые 10 товаров
SELECT *
FROM products
LIMIT 10;

-- 7. 10 товаров, начиная с 11-й записи (первые 10 пропускаем)
SELECT *
FROM products
ORDER BY id
LIMIT 10 OFFSET 10;

-- 8. 5 случайных товаров
SELECT *
FROM products
ORDER BY RANDOM()
LIMIT 5;

-- 9. Все категории без DISTINCT, по алфавиту (с повторами)
SELECT category
FROM products
ORDER BY category ASC;

-- 10. Все товары: сначала по категории, потом по названию
SELECT *
FROM products
ORDER BY category, name;
