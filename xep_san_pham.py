import random
import timeit


ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    return [
        ["DMX104", "Nồi cơm điện", 1290],
        ["DMX101", "Quạt đứng", 690],
        ["DMX107", "Máy xay sinh tố", 890],
        ["DMX102", "Bàn ủi hơi nước", 690],
        ["DMX110", "Lò vi sóng", 2190]
    ]


def add_product(products, code, name, price_text):
    code = code.strip().upper()

    if len(code) != 6 or code[:3] != "DMX" or not code[3:].isdigit():
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    for product in products:
        if product[0] == code:
            raise ValueError(f"Mã đã có: {code}")

    name = name.strip()
    if name == "":
        raise ValueError("Tên sản phẩm không được để trống")

    try:
        price = int(price_text.strip())
    except (ValueError, TypeError, AttributeError):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    if price < 10 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([code, name, price])
    return code


def sort_products(products, algorithm):
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    result = []
    for product in products:
        result.append(product.copy())

    count = 0
    n = len(result)

    if algorithm == "selection":
        for i in range(n - 1):
            min_index = i

            for j in range(i + 1, n):
                count += 1

                if result[j][2] < result[min_index][2]:
                    min_index = j
                elif result[j][2] == result[min_index][2]:
                    if result[j][0] < result[min_index][0]:
                        min_index = j

            result[i], result[min_index] = result[min_index], result[i]

    elif algorithm == "bubble":
        for i in range(n - 1):
            swapped = False

            for j in range(n - 1 - i):
                count += 1

                if result[j][2] > result[j + 1][2]:
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True
                elif result[j][2] == result[j + 1][2]:
                    if result[j][0] > result[j + 1][0]:
                        result[j], result[j + 1] = result[j + 1], result[j]
                        swapped = True

            if swapped == False:
                break

    elif algorithm == "insertion":
        for i in range(1, n):
            current = result[i]
            j = i - 1

            while j >= 0:
                count += 1

                if result[j][2] > current[2]:
                    result[j + 1] = result[j]
                    j -= 1
                elif result[j][2] == current[2] and result[j][0] > current[0]:
                    result[j + 1] = result[j]
                    j -= 1
                else:
                    break

            result[j + 1] = current

    return result, count


def bench(sizes):
    random.seed(5)
    rows = []

    for n in sizes:
        products = []

        for i in range(n):
            code = f"DMX{i % 1000:03d}"
            name = f"San pham {i}"
            price = random.randint(10, 100000)
            products.append([code, name, price])

        selection_data = [p.copy() for p in products]
        bubble_data = [p.copy() for p in products]
        insertion_data = [p.copy() for p in products]

        selection_time = timeit.timeit(
            lambda: sort_products(selection_data, "selection"), number=1
        )
        bubble_time = timeit.timeit(
            lambda: sort_products(bubble_data, "bubble"), number=1
        )
        insertion_time = timeit.timeit(
            lambda: sort_products(insertion_data, "insertion"), number=1
        )

        rows.append((
            n,
            selection_time * 1000,
            bubble_time * 1000,
            insertion_time * 1000
        ))

    return rows
