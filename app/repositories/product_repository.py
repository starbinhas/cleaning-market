from psycopg.rows import dict_row

from app.database.connection import get_connection
from app.models.product import ProductSearchResult

def search_products(
    search_term: str,
    limit: int = 10,
    available_only: bool = False,
) -> list[ProductSearchResult]:
    search_term = search_term.strip()

    if not search_term:
        raise ValueError("Search term cannot be empty")

    if not 1 <= limit <= 50:
        raise ValueError("Limit must be between 1 and 50")

    pattern = f"%{search_term}%"

    query = """
        SELECT
            p.id AS product_id,
            p.name,
            p.brand,
            p.size,
            c.name AS category,
            p.sale_price,
            COALESCE(SUM(sm.quantity_change), 0) > 0
                AS available
        FROM products AS p
        JOIN categories AS c
            ON c.id = p.category_id
        LEFT JOIN stock_movements AS sm
            ON sm.product_id = p.id
        WHERE p.active = TRUE
            AND (
                p.name ILIKE %s
                OR p.brand ILIKE %s
                OR p.size ILIKE %s
                OR c.name ILIKE %s
            )
        GROUP BY p.id, c.name
        HAVING (
            NOT %s
            OR COALESCE(SUM(sm.quantity_change), 0) > 0
        )
        ORDER BY p.name, p.id
        LIMIT %s
    """

    with get_connection() as connection:
        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                query,
                (
                    pattern,
                    pattern,
                    pattern,
                    pattern,
                    available_only,
                    limit
                ),
            )

            rows = cursor.fetchall()

    return [
        ProductSearchResult.model_validate(row)
        for row in rows
    ]