-- 1. Количество поставщиков у каждого товара
SELECT product_id, COUNT(*)
FROM suppliers
GROUP BY product_id
ORDER BY product_id;
