from app.database.connection import get_connection


def main():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) FROM products")
            result = cursor.fetchone()

            print("Database connection successful.")
            print(f"Total products: {result[0]}")


if __name__ == "__main__":
    main()