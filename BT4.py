is_loop = False
while is_loop == False:
    new_staff = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    if new_staff <= 0:
        print("[Lỗi] Số lượng không hợp lệ! Vui lòng nhập 1 con số lớn hơn 0")
    else:
        print("Ghi nhận thành công")
        is_loop = True

'''
Cách giải quyết vấn đề:
    sử dụng vòng lặp while vì không biết trước số lần lặp
    kết hợp với if-else để tiến hành so sánh
'''