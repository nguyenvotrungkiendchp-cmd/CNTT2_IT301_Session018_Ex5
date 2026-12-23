"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh."""
from xep_san_pham import (
    make_products,
    add_product,
    sort_products,
    bench,
    ALGORITHMS
)


def show_menu():
    """Hiển thị menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def show_sort_menu():
    """Hiển thị menu chọn thuật toán."""
    print("1. Selection sort")
    print("2. Bubble sort")
    print("3. Insertion sort")


def main():
    """Vòng lặp menu chính."""
    products = make_products()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        # Chức năng 1: Sắp xếp và hiển thị sản phẩm
        if choice == "1":
            show_sort_menu()
            sort_choice = input("Chọn thuật toán (1-3): ").strip()

            if sort_choice not in ["1", "2", "3"]:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
                continue

            algorithm = ALGORITHMS[int(sort_choice) - 1]
            result, count = sort_products(products, algorithm)

            for product in result:
                print(f"{product[0]} | {product[1]} | {product[2]} nghìn")

            print(f"Số phép so sánh: {count}")

        # Chức năng 2: Thêm sản phẩm
        elif choice == "2":
            code = input("Mã sản phẩm: ")
            name = input("Tên sản phẩm: ")
            price_text = input("Giá (nghìn đồng): ")

            try:
                new_code = add_product(products, code, name, price_text)
                print(f"Đã thêm {new_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Đo thời gian
        elif choice == "3":
            rows = bench((500, 1000, 2000))

            print("n | selection (ms) | bubble (ms) | insertion (ms)")
            for row in rows:
                n, selection_ms, bubble_ms, insertion_ms = row
                print(
                    f"{n} | {selection_ms:.1f} | "
                    f"{bubble_ms:.1f} | {insertion_ms:.1f}"
                )

        # Chức năng 4: Thoát
        elif choice == "4":
            print("Tạm biệt!")
            break

        # Lựa chọn không hợp lệ
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
