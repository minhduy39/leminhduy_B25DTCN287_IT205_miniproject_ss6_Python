qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print("   HỆ THỐNG QUẢN LÝ KHO HÀNG   ")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-5): ")
    
    if choice == "5":
        print("\nCảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
        break
        
    elif choice == "1":
        print("\n--- BÁO CÁO TỒN KHO CHI TIẾT ---")
        
        print(f"Laptop ({qty_laptop}): ", end="")
        for i in range(qty_laptop):
            print("*", end="")
        print() 
        
        print(f"Phone ({qty_phone}): ", end="")
        for i in range(qty_phone):
            print("*", end="")
        print() 
        
        print(f"Tablet ({qty_tablet}): ", end="")
        for i in range(qty_tablet):
            print("*", end="")
        print()

    elif choice == "4":
        print("\n--- HỆ THỐNG CẢNH BÁO ---")
        has_warning = False
        
        if qty_laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {qty_laptop} sản phẩm).")
            has_warning = True
        if qty_phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {qty_phone} sản phẩm).")
            has_warning = True
        if qty_tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {qty_tablet} sản phẩm).")
            has_warning = True
            
        if not has_warning:
            print("Tất cả các mặt hàng đều an toàn (Tồn kho >= 10).")

    elif choice == "2":
        print("\n--- NHẬP KHO HÀNG HÓA ---")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")
        item_choice = input("Chọn mặt hàng muốn nhập (1-3): ")
        
        if item_choice not in ["1", "2", "3"]:
            print("Mặt hàng không hợp lệ! Hủy giao dịch.")
            continue
            
        while True:
            qty_input = int(input("Nhập số lượng cần thêm: "))
            if qty_input >= 0:
                break
            print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
        if item_choice == "1":
            qty_laptop += qty_input
            print(f"Đã nhập thành công {qty_input} Laptop.")
        elif item_choice == "2":
            qty_phone += qty_input
            print(f"Đã nhập thành công {qty_input} Phone.")
        elif item_choice == "3":
            qty_tablet += qty_input
            print(f"Đã nhập thành công {qty_input} Tablet.")

    elif choice == "3":
        print("\n--- XUẤT KHO HÀNG HÓA ---")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")
        item_choice = input("Chọn mặt hàng muốn xuất (1-3): ")
        
        if item_choice not in ["1", "2", "3"]:
            print("Mặt hàng không hợp lệ! Hủy giao dịch.")
            continue
            
        while True:
            qty_output = int(input("Nhập số lượng cần xuất: "))
            if qty_output >= 0:
                break
            print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
        if item_choice == "1":
            if qty_output > qty_laptop:
                print("Không đủ hàng! Hủy giao dịch.")
            else:
                qty_laptop -= qty_output
                print(f"Đã xuất thành công {qty_output} Laptop.")
        elif item_choice == "2":
            if qty_output > qty_phone:
                print("Không đủ hàng! Hủy giao dịch.")
            else:
                qty_phone -= qty_output
                print(f"Đã xuất thành công {qty_output} Phone.")
        elif item_choice == "3":
            if qty_output > qty_tablet:
                print("Không đủ hàng! Hủy giao dịch.")
            else:
                qty_tablet -= qty_output
                print(f"Đã xuất thành công {qty_output} Tablet.")

    else:
        print("Chức năng không hợp lệ! Vui lòng chọn lại từ 1 đến 5.")