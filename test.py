class Product():
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""
        
    def calculate_revenue(self):
        self.total_revenue = self.price * self.quantity_sold - self.discount
        
    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = 'Thấp'
        elif self.total_revenue < 20000000:
            self.revenue_type = 'Trung Bình'
        elif self.total_revenue < 50000000:
            self.revenue_type = 'Khá'
        else:
            self.revenue_type = 'Cao'
    
class ProductManager():
    def __init__(self):
        self.products = []
    
    @staticmethod
    def input_money(message):
        while True:
            try:
                money = float(input(message))
                if money >= 0:
                    return money
                print('Số tiền phải không âm')
            except:
                print('Số tiền không hợp lệ')
                
    def find_product(self, product_id):
        for product in self.products:
            if product_id.strip().upper() == product.id:
                return product
        return
        
    def add_product(self):
        id = input('Nhập mã sản phẩm: ').strip().upper()
        product = self.find_product(id)
        if product is not None:
            print(f'Sản phẩm có mã {id} đã tồn tại')
            return
        name = input('Nhập tên sản phẩm: ')
        price = self.input_money('Nhập giá sản phẩm: ')
        quantity_sold = int(input('Nhập số lượng sản phẩm đã bán: '))
        discount = self.input_money('Nhập số tiền giảm giá cho sản phẩm: ')
        new_product = Product(id, name, price, quantity_sold, discount)
        new_product.calculate_revenue()
        new_product.classify_revenue()
        self.products.append(new_product)
        print('Thêm sản phẩm thành công!')
        
    def show_all(self):
        if not self.products:
            print('Danh sách sản phẩm đang trống')
            return
        print('DANH SÁCH SẢN PHẨM')
        print('-'*100)
        print(f"{'Mã SP':<7} | {'Tên SP':<20} | {'Giá SP':<12} | {'Đã bán':<5} | {'Giảm giá':<12} | {'Lợi nhuận':<15} | {'Loại':<10}")
        print('-'*100)
        for product in self.products:
            print(f"{product.id:<7} | {product.name:<20} | {product.price:<12} | {product.quantity_sold:<5} | {product.discount:<12} | {product.total_revenue:<15} | {product.revenue_type:<10}")
            print('-'*100)
            
    def update_product(self):
        update_id = input('Nhập mã sản phẩm cần sửa: ').strip().upper()
        product = self.find_product(update_id)
        if product is None:
            print(f'Không tìm thấy sản phẩm có mã {update_id}')
            return
        print(f'Tên sản phẩm: {product.name}')
        product.price = self.input_money('Nhập giá bán mới: ')
        product.quantity_sold = int(input('Nhập số lượng đã bán mới: '))
        product.discount = self.input_money('Nhập giảm giá mới: ')
        product.calculate_revenue()
        product.classify_revenue()
        print('Cập nhật sản phẩm thành công!')
        
    def delete_product(self):
        delete_id = input('Nhập mã sản phẩm cần xóa: ').strip().upper()
        product = self.find_product(delete_id)
        if product is None:
            print(f'Không tìm thấy sản phẩm có mã {delete_id}')
            return
        while True:
            confim = input(f'Bạn có muốn xóa sản phẩm có id {delete_id}: (Y/N)').strip().upper()
            if confim == 'Y':
                self.products.remove(product)
                print(f'Đã xóa sản phẩm có mã {delete_id}')
                break
            elif confim == 'N':
                print('Đã hủy thao tác xóa')
                break
            else:
                print('Tháo tác không hợp lệ, chọn lại')
        
    def search_product(self):
        search_name = input('Nhập tên sản phẩm cần tìm: ').strip().upper()
        print('DANH SÁCH SẢN PHẨM TÌM KIẾM')
        print('-'*100)
        print(f"{'Mã SP':<7} | {'Tên SP':<20} | {'Giá SP':<12} | {'Đã bán':<5} | {'Giảm giá':<12} | {'Lợi nhuận':<15} | {'Loại':<10}")
        print('-'*100)
        for product in self.products:
            if search_name in product.name.upper():
                print(f"{product.id:<7} | {product.name:<20} | {product.price:<12} | {product.quantity_sold:<5} | {product.discount:<12} | {product.total_revenue:<15} | {product.revenue_type:<10}")
                print('-'*100)
                
    def product_statistics(self):
        if not self.products:
            print('Chưa có dữ liệu để thống kê!')
            return
        low = 0
        medium = 0
        rather = 0
        high = 0
        for product in self.products:
            if product.revenue_type == 'Thấp':
                low += 1
            elif product.revenue_type == 'Trung Bình':
                medium += 1 
            elif product.revenue_type == 'Khá':
                rather += 1
            elif product.revenue_type == 'Cao':
                high += 1
        print(f'''THỐNG KÊ SẢN PHẨM
Tổng số sản phẩm: {len(self.products)}
Số sản phẩm doanh thu Thấp: {low}
Số sản phẩm doanh thu Trung Bình: {medium}
Số sản phẩm doanh thu Khá: {rather}
Số sản phẩm doanh thu Cao: {high}''')
    
list_product = ProductManager()       
        
def main():
    while True:
        choice = input('''
================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
=====================================
Nhập lựa chọn của bạn: ''')
        match choice:
            case '1':
                list_product.show_all()
            case '2':
                list_product.add_product()
            case '3':
                list_product.update_product()
            case '4':
                list_product.delete_product()
            case '5':
                list_product.search_product()
            case '6':
                list_product.product_statistics()
            case '7':
                print('Thoát chương trình')
                break
            case _:
                print('Lựa chọn không hợp lệ')
                
if __name__ == '__main__':
    main()
            