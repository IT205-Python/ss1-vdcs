print('---- THÔNG TIN BỆNH NHÂN ----')
name_patient = input('Nhập tên bệnh nhân: ')
medical_id = input('Nhập mã bệnh án: ')
deparment = input('Nhập khoa: ')


print('\n--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---')
print('Bệnh Nhân: ',name_patient, end = ' - ')
print('Mã Bệnh Án: ',medical_id, end = ' - ')
print('Chuyển tới: ',deparment)

# Phân tích input/output
# Input: name_patient, medical_id, deparment kiểu dữ liệu str
# Output: Họ tên bệnh nhân, Mã bệnh án, Chuyển tới khoa nào

# Sử dụng hàm input() để nhập dữ liệu từ bàn phím.
# Sử dụng hàm print() để hiển thị thông tin đã nhập thành phiếu khám bệnh.