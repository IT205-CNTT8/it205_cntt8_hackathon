cart_items = 0
while True:
    print("===================================")
    print("1.Hiển thị nhật kí giao dịch: ")
    print("2.gi nhận giao dịch mới: ")
    print("3.Cập nhật chứng từ giao dịch: ")
    print("4.Xóa lỗi giao dịch: ")
    print("5.Tìm kiếm giao dịch ")
    print("6.Thống kê tổng dòng tiền: ")
    print("===================================")
    user_choice = input("Mời bạn chọn chức năng (1-5): ").strip()
    print("-" * 45)
    if user_choice == "1":

            print("Mã định danh giao dịch: ",definition_code)
            print("Nội dung/Lý do thu chi: ",Content)
            print("Loại thu chi(Thu/Chi): ",revenue_or_expenditure)
            print("số tiền phát sinh: ",money_arises)
            print("Thuế ấp dụng:",tax)
            print("Số tiền thực tế(sau thuế): ",after_tax_money)
            after_tax_money = money_arises * (1 + tax/100)
            print("Phân loại hạng mục quy mô: ")
              
            if after_tax_money < 2000000 :
                 print("nhỏ")
            elif 2000000>=after_tax_money<10000000:
                 print("Vừa")
            elif 10000000>=after_tax_money<50000000:
                 print("lớn")
            elif after_tax_money>=50000000:
                print("rất lớn")
            else:
                 print("vui lòng nhập thuế")
            print("Phân loại hạng mục quy mô: ")
            continue
    elif user_choice =="2":

        definition_code = str(input("Nhập mã định danh giao dịch: "))
        Content = str(input("Nội dung/Lý do thu chi: "))
        revenue_or_expenditure = str(input("Loại giao dịch(Thu/Chi): "))
        money_arises = int(input("Số tiền phát sinh: "))
        tax = int(input("Thuế ấp dụng: "))
        continue
    