"""Xếp sản phẩm theo giá bằng ba thuật toán sắp xếp."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Dữ liệu mẫu có sẵn."""
    return [
        ["DMX104", "Nồi cơm điện", 1290],
        ["DMX101", "Quạt đứng", 690],
        ["DMX107", "Máy xay sinh tố", 890],
        ["DMX102", "Bàn ủi hơi nước", 690],
        ["DMX110", "Lò vi sóng", 2190]
    ]


def add_product(products, code, name, price_text):
    """Kiểm tra và thêm một sản phẩm mới."""

    # Bước 1: Chuẩn hóa mã sản phẩm
    code = code.strip().upper()

    # Bước 2: Kiểm tra mã có đúng dạng DMX + 3 chữ số không
    if len(code) != 6 or not code.startswith("DMX") or not code[3:].isdigit():
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    # Bước 3: Kiểm tra mã đã tồn tại chưa
    for product in products:
        if product[0].upper() == code:
            raise ValueError(f"Mã đã có: {code}")

    # Bước 4: Kiểm tra tên sản phẩm
    name = name.strip()
    if name == "":
        raise ValueError("Tên sản phẩm không được để trống")

    # Bước 5: Chuyển giá sang số nguyên và kiểm tra giới hạn
    try:
        price = int(price_text.strip())
    except (ValueError, TypeError, AttributeError):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    if price < 10 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    # Bước 6: Chỉ thêm khi tất cả dữ liệu hợp lệ
    products.append([code, name, price])
    return code


def sort_products(products, algorithm):
    """Trả về danh sách mới đã sắp xếp và số phép so sánh."""

    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    # Tạo bản sao để không thay đổi danh sách gốc
    result = []
    for product in products:
        result.append(product.copy())

    count = 0
    n = len(result)

    # a đứng sau b nếu giá lớn hơn, hoặc cùng giá nhưng mã lớn hơn
    def greater_than(a, b):
        if a[2] > b[2]:
            return True
        if a[2] == b[2] and a[0] > b[0]:
            return True
        return False

    # 1. SELECTION SORT
    if algorithm == "selection":
        for i in range(n - 1):
            min_index = i

            for j in range(i + 1, n):
                count += 1
                if greater_than(result[min_index], result[j]):
                    min_index = j

            result[i], result[min_index] = result[min_index], result[i]

    # 2. BUBBLE SORT có dừng sớm
    elif algorithm == "bubble":
        for i in range(n - 1):
            swapped = False

            for j in range(n - 1 - i):
                count += 1
                if greater_than(result[j], result[j + 1]):
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True

            # Không đổi chỗ nghĩa là danh sách đã có thứ tự
            if not swapped:
                break

    # 3. INSERTION SORT
    elif algorithm == "insertion":
        for i in range(1, n):
            key = result[i]
            j = i - 1

            while j >= 0:
                count += 1

                if greater_than(result[j], key):
                    result[j + 1] = result[j]
                    j -= 1
                else:
                    break

            result[j + 1] = key

    return result, count


def bench(sizes):
    """Đo thời gian ba thuật toán trên dữ liệu ngẫu nhiên."""

    rng = random.Random(5)
    rows = []

    for n in sizes:
        # Tạo dữ liệu trước khi đo thời gian
        products = []
        for i in range(n):
            code = f"DMX{i % 1000:03d}"
            name = f"San pham {i}"
            price = rng.randint(10, 100000)
            products.append([code, name, price])

        # Chuẩn bị bản sao riêng cho từng thuật toán
        selection_data = [p.copy() for p in products]
        bubble_data = [p.copy() for p in products]
        insertion_data = [p.copy() for p in products]

        selection_time = timeit.timeit(
            lambda: sort_products(selection_data, "selection"),
            number=1
        )
        bubble_time = timeit.timeit(
            lambda: sort_products(bubble_data, "bubble"),
            number=1
        )
        insertion_time = timeit.timeit(
            lambda: sort_products(insertion_data, "insertion"),
            number=1
        )

        rows.append((
            n,
            selection_time * 1000,
            bubble_time * 1000,
            insertion_time * 1000
        ))

    return rows
