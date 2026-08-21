"""

MÃ HÓA MẬT KHẨU:

Khi đăng kí tài khoản : Hệ thống sẽ dùng các kĩ thuật để mã hóa mật khẩu để lưu vào database
Vd: 12345 ---> abcxyz...
    12345(account khác) ---> mnpqxy...
    abcxyz(Password đã mã hóa) gồm 4 phần:
        1. Tên kĩ thuật mã hóa
        2. Cost (chi phí mã hóa)
        3. Salt 
        4. Hast(chuỗi mật khẩu sau mã hóa)
Khi đăng nhập tài khoản:
    B1: Nhập tài khoản, mật khẩu
    B2: Hệ thống kiểm tra tên tài khoản với dữ liệu trong database
        + Sai: Drop
        + Đúng : Lấy chuỗi mật khẩu đã được mã hóa 
    B3: Từ chuỗi mật khẩu đã được mã hóa lấy ra Salt + Password người dùng nhập sau đó verify
    
*** MÃ HÓA 1 CHIỀU

Các Hacker muốn hack mật khẩu thì đầu tiên phải có được chuỗi mã hóa trong database
sau đó tạo ra các mật khẩu thường được dùng
VD: 123456, admin123, ...
kết hợp với salt để verify với chuỗi đã mã hóa




"""

import bcrypt

def hash_password(password: str) -> str :
    
    salt = bcrypt.gensalt()
    
    hash_password = bcrypt.hashpw(
        password.encode("utf-8"), 
        salt
    )
    

    return hash_password.decode("utf-8")

print("mk1", hash_password("12345"))

# $2b$12$lpPAGiu1HasBv/XWx4kuv.08I5wpmtoSP4bE/nYGUbH6olMGsJwe6
"""
    1. Tên kĩ thuật: $2b
    2. Chi phí : $12
    3. Salt : $lpPAGiu1HasBv/XWx4kuv
    4. Mật khẩu sau mã hóa: 08I5wpmtoSP4bE/nYGUbH6olMGsJwe6

"""
# $2b$12$LH6kzKhZtmN12oU5iQ0cjeVOxqzODVi8AIkvkE4LaVmdBAHjAxGAy
# $2b$12$r3Wf3LpyGqz0Ma2pm4hX9OU0vrUtRIEMjZvXohmKX86njMuzIPHBW


def verify_password(password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw( 
        password.encode('utf-8'),
        hashed_password.encode('utf-8')  
    )

print(verify_password("12345", "$2b$12$lpPAGiu1HasBv/XWx4kuv.08I5wpmtoSP4bE/nYGUbH6olMGsJwe6"))