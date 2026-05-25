transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction.strip()

parts = transaction.split(" - ")

student_name = parts[0].title()
course_code = parts[1]
amount = parts[2] 
status = part[3].upper()

print("Học viên: ", student_name)
print("Khóa học: ", course_code)
print("Số tiền: ", amount, "VND")
print("Trạng thái: ", status) 

# Phân tích lỗi : 
# Vì sao transaction.strip() kh làm thay đổi trực tiếp chuỗi ban đầu ? 
# Kiểu chuỗi trong Py mang tính bất biến . strip() chỉ dọn dẹp khoảng trắng và sinh ra một chuỗi hoàn toàn mới trong bộ nhớ. Do code trên kh gán chuỗi mới 
# này cho biến nào => kết quả lập tức bị hệ thống loại bỏ
# Chuỗi giao dịch thực tế được phân tách bằng ký tự nào ? 
# Nhìn vào chuỗi gốc , các trường thông tin được ngăn cách với nhau bởi ký tự '|'
# Vì sao transaction.split("|") là sai ?
# Vì dấu " - " không phải là ranh giới giữa các thông tin. Dấu này chỉ vô tình xuất hiện ở "PYTHON-01"
# Sau khi tách, dữ liệu trong parts bị lẹch như thế nào ? 
# parts[0] sẽ là "   nguyEN vAn a | PYTHON"
# parts[1] sẽ là "01 | 15000000 | paid   "
# Chương trình sẽ lập tức báo lỗi khi chạy đến dòng parts[2] vì mảng chỉ có 2 phần tử (0 và 1) không hề có 2 và 3
# Vì sao cần .strip() lại từng phần khi split() ?
# Xung quanh dấu '|' trong chuỗi gốc chứa khoảng trắng . Khi bạn split("|"), những khoảng trắng này sẽ bị dính lại vào 2 dấu của từng mảng nhỏ. Nếu không, 
# nó sẽ dọn dẹp từng mảng , dữ liệu sẽ bị rác khoảng trắng , gây lỗi khi lưu vào cơ sở dữ liệu hoặc khi định dạng 
# Vì sao cần chuyển amount từ chuỗi sang số trước khi định dạng tiền ?
# Sau khi dùng .split() mọi phần tử thu được đều mang kiểu dữ liệu str . Cấc quy tắc định dạng tiền tệ hiện đại trong PY chỉ hoạt động trên các kiểu dữ liệu 
# Toán học. Nếu cố định kiểu dữ liệu tiền tệ là một chuỗi , hệ thống sẽ báo lỗi 

# Sửa
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

parts = transaction.split("|")

stuent_name = part[0].strip().title()
course_code = part[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

print("Học viên: ", student_name)
print("Khóa học: ", course_code)
print(f"Số tiền: {amount:,} VND")
print("Trangj thái: ", status)