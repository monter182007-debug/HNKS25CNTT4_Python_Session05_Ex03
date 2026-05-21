# 1.Nhap va kiem tra so luong phong hoc
num_rooms = int(input("Nhap so luong phong hoc can kiem tra: "))

if num_rooms <=0:
    print("So luong phong hoc ko hop le!")
else:
    # Bien co dung chuong trinh
    should_stop_program=False
    # 2 Duyet qua tung phong
    for i in range(num_rooms):
        # Neu kich hoat bay 3 thi dung chuong trinh 
        if should_stop_program == True:
            break
        # Nhap so hang ghe va so ghe
        print("---------------------")
        num_rows=int(input(f"Nhap so hang ghe cua phong {i+1}: "))
        num_seats=int(input(f"Nhap so ghe cua phong {i+1}: "))

        # 3 Kiem tra bay 3: So hang ghe hoac so ghe > 10
        if num_rooms > 10 or num_seats > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            should_stop_program=True
            continue

        # 3 Kiem tra bay 2: So hang so ghe ko hop le
        if num_rooms <=0 or num_seats <=0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        # 4 In du lieu
        print(f"Sơ đồ chỗ ngồi phòng học {i+1}")
        for row in range(num_rows):
            for seat in range(num_seats):
                print("*",end="")
            print()
