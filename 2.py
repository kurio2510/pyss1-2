# CODE cũ
print (" --- HỆ THỐNG NHẬP CHI SỐ SINH TÔN --- ")
name_patient = input ("Nhập tên bệnh nhân : ")
weight = input ("Nhập cân nặng bệnh nhân : ")

print (" --- KIẾM TRA DỮ LIỆU LƯU TRỮ --- ")
print ("Bệnh nhân : " , name_patient)
print ("Cân nặng dã nhập : ", weight)

# Trường nhóm IT viết thêm dòng này dể kiểm tra dữ liệu của cân nặng
print ("CẢNH BÁO - Kiểu dữ Liệu dang lưu là : ", type(weight))

# (1) Phân tích lỗi
# Hàm input() trong Python dùng để nhận dữ liệu từ bàn phím do người dùng nhập vào
# Trong Python, dữ liệu nhận từ input() luôn có kiểu chuỗi (str) mặc định

# (2) Sửa lỗi
# CODE mới
print(" --- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN --- ")
name_patient = input("Nhập tên bệnh nhân: ")
weight = float(input("Nhập cân nặng bệnh nhân: "))

print(" --- KIỂM TRA DỮ LIỆU LƯU TRỮ --- ")
print("Bệnh nhân : ", name_patient)
print("Cân nặng đã nhập : ", weight)

# Trường nhóm IT viết thêm dòng này dể kiểm tra dữ liệu của cân nặng
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là: ", type(weight))