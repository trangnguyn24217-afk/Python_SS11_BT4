product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "status": "Còn hàng"
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
        "status": "Còn hàng"
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "status": "Sắp hết hàng"
    }
]

while True:
    print("""
          ===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
          1. Hiện thị danh sách sản phẩm và cảnh báo tồn kho
          2. Bán sản phẩm cho khách hàng
          3. Nhập thêm hàng vào kho
          4. Xem báo cao doanh thu 
          5. Thoát chương trình
          """)
    choose = int(input("Mời nhập lựa chọn: "))
    match choose:
        case 1:
            print("Danh sách sản phẩm hiện tại: ")
            for index, value in enumerate(product_list):
                print(f"{index + 1}. Mã SP: {product_list[index]["product_id"]} | Tên: {product_list[index]["product_name"]} | Giá: {product_list[index]["price"]} | Tồn kho: {product_list[index]["quantity"]} | Đã bán: {product_list[index]["sold"]} | Trạng thái: {product_list[index]["status"]}")
        case 2:
            findId = input("Nhập mã sản phẩm khách hàng muốn mua: ").strip().upper()
            customer = int(input("Nhập số lượng khách mua"))
            tongTien = 0
            found = False
            for i in range(len(product_list)):
                if findId == product_list[i]["product_id"]:
                    found = True
                    product_list[i]["quantity"] = product_list[i]["quantity"] - customer
                    product_list[i]["sold"] += customer
                    if product_list[i]["quantity"] <= 5:
                        product_list[i]["status"] = "Sắp hết hàng"
                    elif product_list[i]["quantity"] == 0:
                        product_list[i]["status"] = "Hết hàng"
                    else: 
                        product_list[i]["status"] = "Còn hàng"
                    tongTien = customer * product_list[i]["price"]
                if not found:
                    print("Đơn hàng không có trong giỏ hàng !")
            print(f"Tổng số tiền mà khách hàng cần thanh toán là: {tongTien}")
        case 3: 
            findId = input("Nhập mã sản phẩm cần được thêm vào: ")
            quantity_add = int(input("Nhập số lượng nhập thêm: "))
            found = False
            for i in range(len(product_list)):
                if findId == product_list[i]["product_id"]:
                    found = True
                    product_list[i]["quantity"] += quantity_add
                    if product_list[i]["quantity"] <= 5:
                        product_list[i]["status"] = "Sắp hết hàng"
                    elif product_list[i]["quantity"] == 0:
                        product_list[i]["status"] = "Hết hàng"
                    else: 
                        product_list[i]["status"] = "Còn hàng"
            if not found:
                print("Đơn hàng không có trong giỏ hàng !")
        case 4:
            doanhThu = 0
            total = 0
            max_revenue = 0
            best_product = None
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            for index, value in enumerate(product_list):
                doanhThu = product_list[index]["price"] * product_list[index]["sold"]
                print(f"{index + 1}. {product_list[index]["product_name"]} | Đã bán: {product_list[index]["quantity"]} | Doanh thu: {doanhThu}")
                total += doanhThu
                if doanhThu > max_revenue:
                    max_revenue = doanhThu
                    best_product = value
            print(f"Tổng doanh thu: {total}")
            print(f"Sản phẩm bán chạy nhất: {best_product}")
        case 5:
            print("Chương trình kết thúc !!!!!")
            break
        case _:
            print("Kí tự không hợp lệ. Vui lòng nhập lại !!!!!!")
            break            
                
            