from app.repositories.product_repository import search_products


def main():
    search_term = input("Search for a product: ")

    products = search_products(search_term)

    if not products:
        print("No products found.")
        return

    for product in products:
        print(product.model_dump_json(indent=2))

if __name__ == "__main__":
    main()