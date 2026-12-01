import psycopg2

connection = None
cursor = None
try:
    # Подключаемся к базе в контейнере postgres_student (данные из docker-compose.yml задания 5-7)
    connection = psycopg2.connect(
        host="localhost",        # контейнер доступен через localhost
        port="5435",             # порт с нашей стороны из секции ports
        user="postgres",         # POSTGRES_USER
        password="student",      # POSTGRES_PASSWORD
        database="student_task"  # POSTGRES_DB
    )
    print("Подключение к базе данных прошло успешно!")

    cursor = connection.cursor()

    # Первые 10 строк: название товара, категория и цена (JOIN двух таблиц)
    cursor.execute("""
        SELECT p.name, p.category, pr.price
        FROM products AS p
        JOIN prices AS pr ON p.id = pr.product_id
        ORDER BY p.id, pr.price
        LIMIT 10;
    """)
    rows = cursor.fetchall()

    for row in rows:
        print(f"{row[0]} ({row[1]}): {row[2]} руб.")
except Exception as error:
    print(f"Ошибка: {error}")
finally:
    # Закрываем курсор и соединение
    if cursor is not None:
        cursor.close()
    if connection is not None:
        connection.close()
