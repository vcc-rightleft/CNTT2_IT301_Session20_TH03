"""Chương trình menu dòng lệnh lọc sản phẩm theo giá Nguyễn Kim. Chạy: python main.py"""
from loc_gia import make_catalog, money, check_price, in_range, below, at_least, suggest, add_product


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. NK1007 | Nồi chiên không dầu | 2.490.000đ" và dòng tổng."""
    for k, (price, code, name) in enumerate(rows, 1):
        print("%d. %s | %s | %s" % (k, code, name, money(price)))
    print("Có %d sản phẩm" % len(rows))


def filter_menu(catalog):
    """Menu phụ lọc giá: 1 trong khoảng, 2 dưới mức giá, 3 từ mức giá trở lên, 4 quay lại."""
    print("1. Trong khoảng giá")
    print("2. Dưới mức giá")
    print("3. Từ mức giá trở lên")
    print("4. Quay lại")
    choice = input("Chọn cách lọc (1-4): ").strip()
    if choice == "1":
        low_text = input("Giá từ: ")
        high_text = input("Giá đến: ")
        rows = in_range(catalog, check_price(low_text), check_price(high_text))
    elif choice == "2":
        rows = below(catalog, check_price(input("Mức giá: ")))
    elif choice == "3":
        rows = at_least(catalog, check_price(input("Mức giá: ")))
    elif choice == "4":
        return
    else:
        raise ValueError("Lựa chọn lọc phải từ 1 đến 4")
    show_rows(rows)


def format_product(product):
    """Định dạng một gợi ý, kể cả khi không có sản phẩm phù hợp."""
    if product is None:
        return "không có"
    price, code, name = product
    return f"{code} | {name} | {money(price)}"


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()
    # Tạo tập mã một lần và cập nhật khi thêm sản phẩm.
    codes = {product[1] for product in catalog}
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_rows(catalog)
            elif choice == "2":
                filter_menu(catalog)
            elif choice == "3":
                budget = check_price(input("Ngân sách: "))
                best, over = suggest(catalog, budget)
                print("Vừa túi tiền nhất:", format_product(best))
                print("Rẻ nhất vượt ngân sách:", format_product(over))
            elif choice == "4":
                price_text = input("Giá: ")
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                product, pos = add_product(catalog, codes, price_text, code, name)
                print(f"Đã thêm {product[1]} ở vị trí {pos + 1}")
            elif choice == "5":
                print(f"Danh mục có {len(catalog)} sản phẩm. Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
