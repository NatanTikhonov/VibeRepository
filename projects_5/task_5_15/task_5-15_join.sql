-- 1. Название товара и его цены (products -> p, prices -> pr)
SELECT
    p.name AS "Название товара",
    pr.price AS "Цена"
FROM products AS p
JOIN prices AS pr ON p.id = pr.product_id
ORDER BY p.id, pr.price;
