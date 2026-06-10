"""
HỆ THỐNG PHÂN TÍCH DỮ LIỆU SẢN PHẨM (E-Commerce Analytics)
"""

import functools

# Danh sách sản phẩm toàn cục
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


# ====================== HELPER FUNCTIONS ======================

def parse_product(product_str: str):
    """Tách chuỗi sản phẩm thành dictionary, xử lý lỗi định dạng"""
    try:
        parts = product_str.split('-')
        if len(parts) != 4:
            print(f"Bỏ qua sản phẩm do sai cấu trúc: {product_str}")
            return None
        code, name, price_str, rating_str = parts
        return {
            'code': code.strip(),
            'name': name.strip(),
            'price': int(price_str.strip()),
            'rating': float(rating_str.strip())
        }
    except (ValueError, IndexError):
        print(f"Bỏ qua sản phẩm do lỗi dữ liệu: {product_str}")
        return None


def product_key(product_str: str):
    """Key function cho sắp xếp: (rating giảm dần, price tăng dần)"""
    data = parse_product(product_str)
    if data is None:
        return (0, 0)
    # Dùng tuple: -rating để giảm dần, price để tăng dần
    return (-data['rating'], data['price'])


# ====================== CHỨC NĂNG ======================

def display_labels(products):
    """Chức năng 1: Hiển thị tem nhãn sản phẩm"""
    print("\n--- DANH SÁCH TEM NHÃN ---")
    template = "Mã: {code:<10} | Tên: {name:<25} | Giá: {price:,} VND | Rating: {rating}*"
    
    for prod_str in products:
        data = parse_product(prod_str)
        if data:
            print(template.format_map(data))


def smart_sort(products):
    """Chức năng 2: Sắp xếp thông minh (Rating cao → thấp, Giá thấp → cao)"""
    print("\n--- SẮP XẾP SẢN PHẨM ---")
    # Sử dụng lambda + key function
    products.sort(key=product_key)
    
    print("Đã sắp xếp thành công! Danh sách sau khi sắp xếp:")
    for i, prod in enumerate(products, 1):
        print(f"{i}. {prod}")


def calculate_total_value(products):
    """Chức năng 3: Tính tổng giá trị kho hàng bằng reduce"""
    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    
    # List Comprehension trích xuất giá
    prices = []
    for prod_str in products:
        data = parse_product(prod_str)
        if data:
            prices.append(data['price'])
    
    if not prices:
        print("Tổng giá trị các mặt hàng hiện tại là: 0 VND.")
        return 0
    
    # Sử dụng functools.reduce để tính tổng
    total = functools.reduce(lambda x, y: x + y, prices)
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")
    return total


# ====================== MENU CHÍNH ======================
def main():
    global product_list
    
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        match choice:
            case "1":
                display_labels(product_list)
            case "2":
                smart_sort(product_list)
            case "3":
                calculate_total_value(product_list)
            case "4":
                print("\nĐã đóng hệ thống. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1-4.")


if __name__ == "__main__":
    main()