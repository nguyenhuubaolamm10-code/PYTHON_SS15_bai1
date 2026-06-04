inventory_stock = 100
total_revenue = 0.0


def add_stock(amount):
    """
    Thêm hàng vào kho.

    Parameters:
        amount (int): Số lượng sản phẩm nhập thêm.
    """
    global inventory_stock
    if amount <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def process_sale(quantity):
    """
    Kiểm tra tồn kho trước khi bán.

    Parameters:
        quantity (int): Số lượng khách muốn mua.

    Returns:
        bool: True nếu đủ hàng, False nếu không đủ.
    """
    if quantity <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return False
    if quantity > inventory_stock:
        print(
            f"Lỗi: Không đủ hàng trong kho. "
            f"Tồn kho hiện tại chỉ còn {inventory_stock}."
        )
        return False
    return True


def calculate_final_price(quantity, price):
    """
    Tính tổng tiền cuối cùng sau giảm giá và VAT.

    Returns:
        tuple: (subtotal, discount, vat, final_total)
    """
    subtotal = quantity * price
    discount = 0
    if subtotal >= 1000:
        discount = subtotal * 0.1
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat
    return subtotal, discount, vat, final_total


def sale_product():
    global inventory_stock
    global total_revenue

    quantity = input("Nhập số lượng mua: ")
    if not quantity.isdigit():
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    price = input("Nhập đơn giá ($): ")

    # Cho phép nhập số thực như 150.5
    if not price.replace(".", "", 1).isdigit():
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    quantity = int(quantity)
    price = float(price)

    if quantity <= 0 or price <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    if not process_sale(quantity):
        return

    subtotal, discount, vat, final_total = calculate_final_price(quantity, price)

    inventory_stock -= quantity
    total_revenue += final_total

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
    print(f"Tạm tính: ${subtotal}")
    print(f"Giảm giá (10%): ${discount}")
    print(f"Thuế VAT (8%): ${vat}")
    print(f"Tổng thanh toán: ${final_total}")
    print("Đã bán thành công!")


def print_report():
    """
    Hiển thị báo cáo tồn kho và doanh thu hiện tại.
    """
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")


def main():
    while True:
        select = input("""
    ========== TECHSTORE MANAGEMENT SYSTEM ==========
    1. Nhập thêm hàng vào kho
    2. Bán hàng (Tính toán hóa đơn)
    3. Xem báo cáo tổng quan
    4. Thoát chương trình
    =================================================
    Chọn chức năng (1-4):
    """)

        match select:
            case "1":
                print("--- NHẬP HÀNG ---")
                while True:
                    amount = input("Nhập số lượng sản phẩm muốn thêm: ")
                    if not amount.isdigit():
                        print("Dữ liệu nhập vào phải lớn hơn 0.")
                        continue
                    amount = int(amount)
                    add_stock(amount)
                    break
            case "2":
                sale_product()
            case "3":
                print_report()
            case "4":
                print("Đã thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")


main()

    