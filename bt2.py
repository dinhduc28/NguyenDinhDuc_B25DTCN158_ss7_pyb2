"""
1. Vì sao transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu?
-Trong Python, kiểu dữ liệu string là immutable (không thể thay đổi trực tiếp).
- strip() tạo ra một chuỗi mới đã được xóa khoảng trắng.

2. Chuỗi giao dịch thực tế được phân tách bằng ký tự nào?

- Chuỗi dữ liệu được ngăn cách bằng dấu: |

3. Vì sao transaction.split("-") là sai?
-Dữ liệu chính không được phân tách bằng dấu -.
-Dấu - chỉ xuất hiện bên trong mã khóa học PYTHON-01.

4.Sau khi tách bằng sai delimiter, dữ liệu trong parts bị lệch như thế nào?
 Không còn đủ 4 phần:
-Họ tên
-Khóa học
-Số tiền
-Trạng thái
nên khi truy cập sẽ lỗi

4. Vì sao cần .strip() lại từng phần sau khi split()?

-Sau khi tách bằng |, dữ liệu vẫn còn khoảng trắng dư.
- nên ko dùng thì kết quả hiển thị sẽ bị thừa khoảng trắng

4.Vì sao cần chuyển amount từ chuỗi sang số trước khi định dạng tiền?
-Đây là kiểu chuỗi (str).
-thì cần chuyển sang số nguyên

"""



transaction = "   nguyEN vAn a | PYTHON-01 | 15000000 | paid   "

transaction = transaction.strip()


parts = transaction.split("|")


student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()


formatted_amount = f"{amount:,}"

# Hiển thị kết quả
print("===== THÔNG TIN GIAO DỊCH =====")
print("Học viên :", student_name)
print("Khóa học :", course_code)
print("Số tiền  :", formatted_amount, "VND")
print("Trạng thái:", status)