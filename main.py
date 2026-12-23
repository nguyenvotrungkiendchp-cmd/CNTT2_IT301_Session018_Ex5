from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def main():
    products = make_products()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("1. Selection sort")
            print("2. Bubble sort")
            print("3. Insertion sort")

            sort_choice = input("Chọn thuật toán (1-3): ").strip()

            if sort_choice not in ["1", "2", "3"]:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
                continue

            algorithm = ALGORITHMS[int(sort_choice) - 1]
            result, count = sort_products(products, algorithm)

            for product in result:
                print(f"{product[0]} | {product[1]} | {product[2]} nghìn")

            print(f"Số phép so sánh: {count}")

        elif choice == "2":
            code = input("Mã sản phẩm: ")
            name = input("Tên sản phẩm: ")
            price_text = input("Giá (nghìn đồng): ")

            try:
                new_code = add_product(products, code, name, price_text)
                print(f"Đã thêm {new_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            rows = bench((500, 1000, 2000))

            print("n | selection (ms) | bubble (ms) | insertion (ms)")
            for row in rows:
                n, selection_ms, bubble_ms, insertion_ms = row
                print(f"{n} | {selection_ms:.1f} | {bubble_ms:.1f} | {insertion_ms:.1f}")

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
