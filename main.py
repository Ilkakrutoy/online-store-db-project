from models import get_products

def main():
    products = get_products()
    for p in products:
        print(p)

if __name__ == "__main__":
    main()
