from app.services.product_service import search_catalog


def main():
    query = input("Search for a product: ")

    available_only = (
        input("Only available products? [y/N]: ")
        .strip()
        .lower() == "y"
    )

    try:
        products = search_catalog(
            query=query,
            available_only=available_only,
        )
    except ValueError as error:
        print(error)
        return

    if not products:
        print("No products found.")
        return

    for product in products:
        print(product.model_dump_json(indent=2))

if __name__ == "__main__":
    main()