from abc import ABC, abstractmethod

class Product(ABC):
    def __init__(self,id,name):
        self.id= id
        self.name= name

    def display_info(self):
        print(f"ID: {self.id}")
        print(f"Tên sản phẩm: {self.name}")

    @abstractmethod
    def calculate_revenue(self):
        pass

    @abstractmethod
    def classify_revenue(self):
        pass

class Total_revenue(Product):
    def __init__(self,id,name,price,quantity_sold,discount):
        super().__init__(id,name)
        self.price= price
        self.quantity_sold= quantity_sold
        self.discount= discount

    def calculate_revenue(self):
        return self.price * self.quantity_sold - self.discount

    def classify_revenue(self):
        revenue = self.calculate_revenue()
            
        if revenue < 5000000:
            return('Thấp')
        elif revenue < 20000000:
            return("Trung bình")
        elif revenue < 50000000:
            return("Khá")
        else:
            return("Cao")

    def display_info(self):
        super().display_info()
        print(f"Giá: {self.price}")
        print(f"Số lượng bán: {self.quantity_sold}")
        print(f"Giảm giá: {self.discount}")
        print(f"Doanh thu: {self.calculate_revenue():,} VNĐ")
        print(f"Xếp loại: {self.classify_revenue()}")

products = [
    Total_revenue("SP001", "Chuột Logitech", 500000, 8, 100000),     
    Total_revenue("SP002", "Màn hình LG", 5000000, 3, 500000),      
    Total_revenue("SP003", "Laptop Asus", 20000000, 4, 1000000),   
    Total_revenue("SP004", "Màn hình Samsung", 4500000, 5, 0),      
    Total_revenue("SP005", "Tai nghe Sony", 2500000, 1, 0)       
]

def show_product(product_list):
    print("\n--- DANH SÁCH SẢN PHẨM ---")

    if not product_list:
        print("Danh sách sản phẩm trống")
        return

    for product in product_list:
        product.display_info()
        print("-" * 30) 

def add_products(product_list):
    new_id = input("Nhập ID sản phẩm: ").strip().upper()

    if not new_id:
        print("ID không được để trống!")
        return

    for product in product_list:
        if product.id == new_id:
            print("ID đã tồn tại!")
            return

    new_name = input("Nhập tên sản phẩm: ").strip()

    if not new_name:
        print("Tên sản phẩm không được để trống!")
        return

    try:
        new_price = float(input("Nhập giá sản phẩm: "))

        if new_price <= 0:
            print("Giá phải lớn hơn 0!")
            return

        new_quantity_sold = int(input("Nhập số lượng bán: "))

        if new_quantity_sold < 0 or new_quantity_sold > 10000:
            print("Số lượng không hợp lệ!")
            return

        new_discount = float(input("Nhập giảm giá: "))

        if new_discount < 0:
            print("Giảm giá không hợp lệ!")
            return

    except ValueError:
        print("Dữ liệu nhập không đúng định dạng!")
        return

    new_product = Total_revenue(
        new_id,
        new_name,
        new_price,
        new_quantity_sold,
        new_discount
    )

    product_list.append(new_product)
    print("Thêm sản phẩm thành công!")

def update_product(product_list):
    id_product = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

    if not id_product:
        print("Mã sản phẩm không được để trống!")
        return

    target_product = None

    for product in product_list:
        if product.id == id_product:
            target_product = product
            break

    if target_product is None:
        print("Không tìm thấy sản phẩm cần cập nhật!")
        return

    try:
        new_price = float(input("Nhập giá mới: "))

        if new_price <= 0:
            print("Giá phải lớn hơn 0!")
            return

        new_quantity_sold = int(input("Nhập số lượng bán mới: "))

        if new_quantity_sold < 0 or new_quantity_sold > 10000:
            print("Số lượng không hợp lệ!")
            return

        new_discount = float(input("Nhập giảm giá mới: "))

        if new_discount < 0:
            print("Giảm giá không hợp lệ!")
            return

    except ValueError:
        print("Dữ liệu nhập không đúng định dạng!")
        return

    target_product.price = new_price
    target_product.quantity_sold = new_quantity_sold
    target_product.discount = new_discount

    print("Cập nhật sản phẩm thành công!")

def delete_product(product_list):
    id_product = input("Nhập mã sản phẩm cần xóa: ").strip()

    for product in product_list:
        if product.id == id_product:
            product_list.remove(product)
            print("Xóa sản phẩm thành công!")
            return

    print("Không tìm thấy sản phẩm!")


def search_product(product_list):
    keyword = input("Nhập tên sản phẩm cần tìm: ").strip().lower()

    found = False

    for product in product_list:
        if keyword in product.name.lower():
            product.display_info()
            print("-" * 30)
            found = True

    if not found:
        print("Không tìm thấy sản phẩm!")


def revenue_statistics(product_list):
    if not product_list:
        print("Danh sách sản phẩm trống!")
        return

    total_revenue = 0
    highest_product = product_list[0]

    for product in product_list:
        revenue = product.calculate_revenue()
        total_revenue += revenue

        if revenue > highest_product.calculate_revenue():
            highest_product = product

    print("\n===== THỐNG KÊ DOANH THU =====")
    print(f"Tổng doanh thu: {total_revenue:,.0f} VNĐ")
    print(
        f"Sản phẩm doanh thu cao nhất: {highest_product.name} - {highest_product.calculate_revenue():,.0f} VNĐ"
    )

while True:
    print(""" 
            ================ =  MENU ================
            1. Hiển thị danh sách sản phẩm
            2. Thêm sản phẩm mới
            3. Cập nhật sản phẩm
            4. Xóa sản phẩm
            5. Tìm kiếm sản phẩm
            6. Thống kê doanh thu
            7. Thoát
            =====================================
        """)    
    choice = input('Nhập vào lựa chon của bạn(1-7): ').strip()
    if not choice.isdigit() or int(choice) not in range(1,8):
        print('Lựa chọn không hợp lệ!')
        continue
    if choice == '1':
        show_product(products)
    elif choice == '2':
        add_products(products)
    elif choice == '3':
        pass
    elif choice == '4':
        delete_product(products)
    elif choice == '5':
        search_product(products)
    elif choice == '6':
        revenue_statistics(products)
    elif choice == '7':
        print('Thoát chương trình...')
        break