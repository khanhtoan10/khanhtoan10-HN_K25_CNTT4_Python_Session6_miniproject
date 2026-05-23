laptop = 0
phone = 0
tablet = 0

while True:
    print("\n--- HỆ THỐNG QUẢN LÝ KHO ---")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("0. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (0-4): ")
    
    if choice == '0':
        print("Đã thoát chương trình. Tạm biệt")
        break
        
    elif choice == '1':
        print("\n--- BÁO CÁO TỒN KHO ---")
        print(f"Laptop ({laptop}): " + '*' * laptop)
        print(f"Phone ({phone}): " + '*' * phone)
        print(f"Tablet ({tablet}): " + '*' * tablet)
        
    elif choice == '2':
        print("\n--- NHẬP KHO ---")
        print("1. Laptop\n2. Phone\n3. Tablet")
        item = input("Chọn mặt hàng muốn nhập (1-3): ")
        
        while True:
            quantity = int(input("Nhập số lượng cần nhập: "))
            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break
                
        if item == '1':
            laptop += quantity
            print(f"Đã nhập {quantity} Laptop vào kho.")
        elif item == '2':
            phone += quantity
            print(f"Đã nhập {quantity} Phone vào kho.")
        elif item == '3':
            tablet += quantity
            print(f"Đã nhập {quantity} Tablet vào kho.")
        else:
            print("Lựa chọn mặt hàng không hợp lệ, giao dịch bị hủy.")
            
    elif choice == '3':
        print("\n--- XUẤT KHO ---")
        print("1. Laptop\n2. Phone\n3. Tablet")
        item = input("Chọn mặt hàng muốn xuất (1-3): ")
        
        while True:
            quantity = int(input("Nhập số lượng cần xuất: "))
            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break
                
        if item == '1':
            if quantity > laptop:
                print("Không đủ hàng. Hủy giao dịch!")
            else:
                laptop -= quantity
                print(f"Đã xuất {quantity} Laptop.")
        elif item == '2':
            if quantity > phone:
                print("Không đủ hàng. Hủy giao dịch!")
            else:
                phone -= quantity
                print(f"Đã xuất {quantity} Phone.")
        elif item == '3':
            if quantity > tablet:
                print("Không đủ hàng. Hủy giao dịch")
            else:
                tablet -= quantity
                print(f"Đã xuất {quantity} Tablet.")
        else:
            print("Lựa chọn mặt hàng không hợp lệ, giao dịch bị hủy.")
            
    elif choice == '4':
        print("\n--- CẢNH BÁO TỒN KHO ---")
        if laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")
        if phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {phone} sản phẩm)")
        if tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {tablet} sản phẩm)")
            
        if laptop >= 10 and phone >= 10 and tablet >= 10:
            print("Tất cả các mặt hàng đều đang ở mức an toàn.")
            
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 0 đến 4.")
