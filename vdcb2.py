print (" --- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT --- ")

# Vòng lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print (" --- Đang xử lý nhân viên số", employee_number, " --- ")

    # Yêu cầu kế toán nhập dữ Liệu
    working_days = int(input ("Nhập số ngày công trong tháng: "))

    # Kiểm tra điều kiện
    if working_days == 0:
        print ("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")

    bonus_amount = working_days * 200000
    print("-> Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VNĐ tiền thưởng!")
    print("------------------------------------------\n")

print ("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")

# Dòng lệnh thông báo thưởng không có điều kiện xuất hiện nên kể cả trường hợp ngày công = 0 thì thông báo thưởng vẫn xuất hiện

# Sửa code
print (" --- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT --- ")

# Vòng lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print (" --- Đang xử lý nhân viên số", employee_number, " --- ")

    # Yêu cầu kế toán nhập dữ Liệu
    working_days = int(input ("Nhập số ngày công trong tháng: "))

    # Kiểm tra điều kiện, thêm else để đảm bảo chỉ  thưởng hoặc chỉ cảnh báo, không xảy ra cả 2 cùng lúc
    if working_days == 0:
        print ("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
    else:
        bonus_amount = working_days * 200000
        print("-> Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VNĐ tiền thưởng!")
        print("------------------------------------------\n")

print ("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")