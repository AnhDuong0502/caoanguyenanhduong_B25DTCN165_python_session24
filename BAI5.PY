class BistroTable:
    _vat_rate = 0.08

    def __init__(self, table_id, capacity):
        self.__table_id = table_id.upper().strip()
        self.capacity = capacity
        self.__current_bill = 0

    @property
    def table_id(self):
        return self.__table_id

    @property
    def current_bill(self):
        return self.__current_bill

    @property
    def status(self):
        if self.__current_bill == 0:
            return "Đang trống"
        return "Có khách"

    @property
    def final_bill(self):
        return self.__current_bill * (1 + BistroTable._vat_rate)

    def order_dish(self, amount):
        if amount <= 0:
            raise ValueError(
                "Vui lòng nhập số tiền là một số nguyên dương!"
            )

        self.__current_bill += amount

    def cancel_dish(self, amount):
        if amount <= 0:
            raise ValueError(
                "Vui lòng nhập số tiền là một số nguyên dương!"
            )

        if amount > self.__current_bill:
            raise ValueError(
                "Lỗi: Số tiền giảm trừ vượt quá giá trị hóa đơn hiện tại!"
            )

        self.__current_bill -= amount

    def checkout(self):
        if self.__current_bill == 0:
            raise ValueError(
                "Lỗi: Bàn này hiện đang trống, không có hóa đơn để thanh toán!"
            )

        food_bill = self.__current_bill
        total = self.final_bill

        self.__current_bill = 0

        return food_bill, total

    @classmethod
    def update_vat_rate(cls, new_rate):
        if not (0 <= new_rate <= 0.2):
            raise ValueError(
                "Tỷ lệ thuế không hợp lệ!"
            )

        cls._vat_rate = new_rate

    @staticmethod
    def validate_table_id(table_id):
        table_id = table_id.upper().strip()

        if (
            not table_id.startswith("TB")
            or len(table_id) < 3
        ):
            return False

        return True


table_records = [
    BistroTable("TB01", 4),
    BistroTable("TB02", 2),
    BistroTable("TB03", 8)
]


def find_table(table_id):
    table_id = table_id.upper().strip()

    for table in table_records:
        if table.table_id == table_id:
            return table

    return None


def display_tables():
    print("\n--- SƠ ĐỒ BÀN ĂN RIKKEI BISTRO ---")

    for index, table in enumerate(table_records, start=1):
        print(
            f"{index}. Mã bàn: {table.table_id} | "
            f"Sức chứa: {table.capacity} người | "
            f"Tạm tính: {table.current_bill:,}đ | "
            f"Trạng thái: {table.status}"
        )

    print("----------------------------------")


def order_dish_menu():
    print("\n--- GỌI MÓN MỚI ---")

    table_id = input(
        "Nhập mã bàn gọi món: "
    ).upper().strip()

    if not BistroTable.validate_table_id(table_id):
        print("Mã bàn không hợp lệ!")
        return

    table = find_table(table_id)

    if not table:
        print("Không tìm thấy bàn!")
        return

    try:
        amount = int(
            input("Nhập giá tiền món ăn mới: ")
        )

        table.order_dish(amount)

        print(
            f">> Thành công: Đã ghi nhận món ăn "
            f"{amount:,}đ vào Bàn '{table.table_id}'."
        )

        print(
            f">> Số tiền tạm tính hiện tại của bàn: "
            f"{table.current_bill:,}đ."
        )

    except ValueError as e:
        print(e)


def cancel_dish_menu():
    print(
        "\n--- HỦY MÓN / GIẢM TRỪ HÓA ĐƠN ---"
    )

    table_id = input(
        "Nhập mã bàn cần hủy món: "
    ).upper().strip()

    if not BistroTable.validate_table_id(table_id):
        print("Mã bàn không hợp lệ!")
        return

    table = find_table(table_id)

    if not table:
        print("Không tìm thấy bàn!")
        return

    try:
        amount = int(
            input("Nhập giá trị món muốn giảm trừ: ")
        )

        table.cancel_dish(amount)

        print(
            f">> Thành công: Đã giảm trừ "
            f"{amount:,}đ khỏi Bàn "
            f"'{table.table_id}' do sự cố bếp."
        )

        print(
            f">> Số tiền tạm tính còn lại: "
            f"{table.current_bill:,}đ."
        )

        if table.current_bill == 0:
            print(
                f">> Bàn '{table.table_id}' hiện đã "
                f"chuyển về trạng thái Đang trống."
            )

    except ValueError as e:
        print(e)


def update_vat_menu():
    print(
        "\n--- CẬP NHẬT THUẾ SUẤT VAT TOÀN NHÀ HÀNG ---"
    )

    print(
        f"[HỆ THỐNG] Thuế suất VAT hiện tại là: "
        f"{BistroTable._vat_rate * 100:.0f}% "
        f"({BistroTable._vat_rate})"
    )

    try:
        new_rate = float(
            input(
                "Nhập thuế suất VAT mới "
                "(ví dụ: 0.1 cho 10%): "
            )
        )

        BistroTable.update_vat_rate(new_rate)

        print(
            f"\n>> Thông báo: Rikkei Bistro cập nhật "
            f"thuế suất VAT mới ở mức "
            f"{new_rate * 100:.0f}% thành công!"
        )

    except ValueError as e:
        print(e)


def checkout_menu():
    print("\n--- THANH TOÁN HÓA ĐƠN ---")

    table_id = input(
        "Nhập mã bàn thanh toán: "
    ).upper().strip()

    if not BistroTable.validate_table_id(table_id):
        print("Mã bàn không hợp lệ!")
        return

    table = find_table(table_id)

    if not table:
        print("Không tìm thấy bàn!")
        return

    try:
        food_bill, total = table.checkout()

        print(
            f"\n--- HÓA ĐƠN THANH TOÁN "
            f"BÀN {table.table_id} ---"
        )

        print(f"Số tiền món ăn: {food_bill:,}đ")

        print(
            f"Thuế suất VAT áp dụng: "
            f"{BistroTable._vat_rate * 100:.0f}%"
        )

        print(
            f"Tổng tiền cần thanh toán "
            f"(gồm thuế): {total:,.0f}đ"
        )

        print("-----------------------------------")

        print(
            f">> Thanh toán thành công! "
            f"Bàn '{table.table_id}' đã được dọn sạch "
            f"và chuyển sang trạng thái Đang trống."
        )

    except ValueError as e:
        print(e)


if __name__ == "__main__":
    
    while True:
        choice = input(
            """
===== HỆ THỐNG ĐIỀU PHỐI BÀN ĂN - RIKKEI BISTRO =====
1. Hiển thị sơ đồ & Trạng thái bàn ăn
2. Gọi món mới (Tăng tiền hóa đơn)
3. Hủy món / Giảm trừ hóa đơn
4. Cập nhật thuế suất VAT toàn nhà hàng
5. Thanh toán hóa đơn & Trả bàn trống
6. Thoát chương trình
=====================================================
Chọn chức năng (1-6):
"""
        )

        match choice:
            case "1":
                display_tables()

            case "2":
                order_dish_menu()

            case "3":
                cancel_dish_menu()

            case "4":
                update_vat_menu()

            case "5":
                checkout_menu()

            case "6":
                print(
                    "\nCảm ơn bạn đã sử dụng hệ thống "
                    "điều phối bàn ăn Rikkei Bistro!"
                )
                break

            case _:
                print("Lựa chọn không hợp lệ!")


