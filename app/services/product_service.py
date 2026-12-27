from app.models.product import ProductSearchResult
from app.repositories.product_repository import search_products


def search_catalog(
    query: str,
    available_only: bool = False,
    limit: int = 10,
) -> list[ProductSearchResult]:
    query = " ".join(query.split())

    if not query:
        raise ValueError("Search query cannot be empty.")

    if len(query) > 120:
        raise ValueError("Search query is too long.")

    if not 1 <= limit <= 20:
        raise ValueError("Limit must be between 1 and 20.")

    return search_products(
        search_term=query,
        available_only=available_only,
        limit=limit,
    )