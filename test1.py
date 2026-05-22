don_gia = int(input("Nhập đơn giá của sản phầm: "))
so_luong = int(input("Nhập số lượng sản phẩm: "))

tong_tien = don_gia * so_luong
if tong_tien >= 1000000:
    tong_tien = tong_tien * 0.1
else:
    print("Không giảm giá") 
print("Số tiền phải thanh toán là:", tong_tien)

pass_word = "123456"
so_lan = 3

while True:
    input_password = input("Nhập mật khẩu: ")
    
    if input_password == pass_word:
        print("Đăng nhập thành công")
        break
    else:
        so_lan -= 1
        print("Mật khẩu sai vui lòng nhập lại")
    if so_lan == 0:
        print("Tài khoản bị khóa")
        break
    

