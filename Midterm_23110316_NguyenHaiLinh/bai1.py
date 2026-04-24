#Bài 1: Ứng dụng To-do List
#Đề bài: Xây dựng một ứng dụng nhỏ giúp người dùng ghi chú các công việc cần làm trong ngày.
#• Yêu cầu:
#o Cho phép người dùng nhập các công việc, lưu vào một danh sách.
#o Hiển thị danh sách ra màn hình kèm theo số thứ tự (Ví dụ: 1. Mua đồ ăn sáng, 2.
#Gửi báo cáo).
#o Ghi đè toàn bộ danh sách công việc đã đánh số thứ tự này vào một file
#todo_list.txt.
#===========================================================================================

import os

# Tạo danh sách
todo_list = []

# Nhập số lượng
so_luong = int(input("Nhập số lượng công việc: "))

# Nhập công việc
for i in range(so_luong):
    cong_viec = input(f"Nhập công việc {i+1}: ")
    todo_list.append(cong_viec)

# Hiển thị
print("\nDANH SÁCH CÔNG VIỆC:")
for i, cv in enumerate(todo_list, start=1):
    print(f"{i}. {cv}")

current_dir = os.path.dirname(os.path.abspath(__file__))

# Tạo đường dẫn file
file_path = os.path.join(current_dir, "todo_list.txt")

with open(file_path, "w", encoding="utf-8") as file:
    file.write("DANH SÁCH CÔNG VIỆC:\n")
    for i, cv in enumerate(todo_list, start=1):
        file.write(f"{i}. {cv}\n")

#DANH SÁCH CÔNG VIỆC:
#1. di hoc
#2. nau an
#3. di choi
#4. da bong
#5. di gym

print("\nĐã lưu file tại:", file_path)