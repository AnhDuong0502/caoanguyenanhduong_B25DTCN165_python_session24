class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if not isinstance(value, int) or value < 0:
            print("Dữ liệu điểm không hợp lệ!")
            return
        self.__points = value

    def add_points(self, amount):
        if not isinstance(amount, int) or amount <= 0:
            print("Dữ liệu điểm không hợp lệ!")
            return

        self.__points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


card1 = MemberCard("Le Van C", 100)

print("=== DỮ LIỆU BAN ĐẦU ===")
print(f"Khách hàng: {card1.customer_name}")
print(f"Điểm hiện tại: {card1.points}")

print("\n=== THỬ GÁN ĐIỂM ÂM ===")
card1.points = -50

print(f"Điểm hiện tại: {card1.points}")

print("\n=== THỬ GÁN ĐIỂM KIỂU CHUỖI ===")
card1.points = "một trăm"

print(f"Điểm hiện tại: {card1.points}")

print("\n=== CỘNG THÊM ĐIỂM ===")
card1.add_points(50)

print(f"Điểm hiện tại: {card1.points}")

print("\n=== KIỂM TRA VOUCHER ===")

bill_amount = 250000

result = MemberCard.is_eligible_for_voucher(bill_amount)

print(f"Hóa đơn: {bill_amount:,} VNĐ")

if result:
    print("Đủ điều kiện nhận Voucher")
else:
    print("Không đủ điều kiện nhận Voucher")