inventory_stock = 100
total_revenue = 0.0


def add_stock(amount):
    """
    Thêm hàng vào kho.
    param amount: int - số lượng muốn thêm
    return: None
    """
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def calculate_final_price(quantity, price):
    """
    Tính tổng tiền cuối cùng sau giảm giá và thuế.
    param quantity: int - số lượng mua
    param price: float - đơn giá
    return: float - tổng tiền cuối cùng
    """
    subtotal = quantity * price
    discount = 0

    if subtotal >= 1000:
        discount = subtotal * 0.10

    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat

    return final_total


def process_sale(quantity):
    """Kiểm tra kho trước khi bán hàng."""
    global inventory_stock

    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    return True


def print_report():
    """
    In báo cáo tổng quan:
    - Tồn kho
    - Tổng doanh thu
    """
    print(f"""
--- BÁO CÁO KINH DOANH ---
Tồn kho hiện tại: {inventory_stock} sản phẩm
Tổng doanh thu: ${total_revenue}
""")


def main():
    global inventory_stock, total_revenue

    while True:
        choice = input("""
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
Chọn chức năng (1-4): """)

        if not choice.isdigit():
            print("Dữ liệu nhập vào phải là số.")
            continue

        choice = int(choice)

        # ===================== NHẬP HÀNG =====================
        if choice == 1:
            print("--- NHẬP HÀNG ---")
            try:
                amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                if amount <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue
                add_stock(amount)
            except ValueError:
                print("Dữ liệu không hợp lệ.")

        # ===================== BÁN HÀNG =====================
        elif choice == 2:
            print("--- BÁN HÀNG ---")
            try:
                quantity = int(input("Nhập số lượng mua: "))
                if quantity <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue

                price = float(input("Nhập đơn giá ($): "))
                if price <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue

                # kiểm tra kho
                if not process_sale(quantity):
                    continue

                # tính tiền
                final_total = calculate_final_price(quantity, price)

                # cập nhật kho + doanh thu
                inventory_stock -= quantity
                total_revenue += final_total

                # in hóa đơn
                subtotal = quantity * price
                discount = subtotal * 0.10 if subtotal >= 1000 else 0
                vat = (subtotal - discount) * 0.08

                print(f"""
-> Hóa đơn chi tiết:
Số lượng: {quantity} | Đơn giá: ${price}
Tạm tính: ${subtotal}
Giảm giá (10%): ${discount}
Thuế VAT (8%): ${vat}
Tổng thanh toán: ${final_total}
Đã bán thành công!
""")

            except ValueError:
                print("Dữ liệu không hợp lệ.")

        # ===================== BÁO CÁO =====================
        elif choice == 3:
            print_report()

        # ===================== THOÁT =====================
        elif choice == 4:
            print("Đã lưu dữ liệu. Thoát chương trình...")
            break

        else:
            print("Sai cú pháp, vui lòng nhập lại.")
            

main()