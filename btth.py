from tabulate import tabulate
class Drink:
    def __init__(self,code,name,price):
        self.code=code
        self.name=name
        self.__price=price
        self.is_available=True
    @property
    def price(self):
        return self.__price
    def toggle_available(self):
        self.is_available=not self.is_available
        
            

menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]
def display_menu(menu):
    new_data = []
    for drink in menu:
        new_data.append([
            drink.code,
            drink.name,
            drink.price,
            "Đang bán" if drink.is_available else "Ngừng bán"
        ])
    print(tabulate(new_data,headers=["Mã", "Tên đồ uống", "Giá", "Trạng thái"],tablefmt="github"))
def add_new_drink(menu):
    while True:
        new_id=input("Nhập mã món:").upper().strip()
        is_found=False
        for drink in menu:
            if drink.code==new_id:
                
                is_found=True
                break
        if is_found:
            print("Mã món không đc trùng với món đã có")
            continue
        else:
            break
    
    while True:
        new_name=input("Nhập tên món:").strip()
        if not new_name:
            print("Tên món không đc trống")
            continue
        else:
            break
    while True:
        try:
            new_price=input("Nhập giá món:")
            if not new_price:
                print("giá bán ko đc để trống")
                continue
            else:
                break
        except ValueError:
            print("Giá phải là số")
    new_drink=Drink(new_id,new_name,new_price)
    menu.append(new_drink)
    
def update_status(menu):
    find_id=input("Nhập mã món:").upper().strip()
    is_found=False
    for drink in menu:
        if drink.code==find_id:
            is_found=True
            drink.toggle_available()
            print("Cập nhật trạng thái thành công")
            break
    if not is_found:
        print("Đồ uống không có trong danh sách")  
while True:
    choice=input("""

=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE===
1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình

==============================================
Chọn chức năng (1-4):
""")
    match choice:
        case "1":
            display_menu(menu)
        case "2":
            add_new_drink(menu)
        case "3":
            update_status(menu)
        case "4":
            print("Thoát chương trình")
            break



