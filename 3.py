# input : chuỗi dữ liệu gốc 
# output : chuỗi dữ liệu đã chuẩn hóa . nhân viên đã đc tìm kiếm 

raw_data = (
  " eMP-001; nguyen van a ;0987654321;sale | "
  "Emp-002; Tran Thi B; 0912-345-678 ; mkt | "
  "EMP-003 ; le van C ; 0988abc123 ; IT "
)

employess_list = []

while True : 
  print("""\n==== HỆ THỐNG QUẢN LÝ NHÂN SỰ ====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa dữ lieu và in báo cáo
3. Tìm kiếm nhân viên theo mã ID
4. Thoát chưong trình
=================================""")
  choice = int(input('Nhập lựa chọn của bạn: '))
  match choice :
    case 1 : 
      print(f"{raw_data}\n")
    case 2 : 
      # Tách từng nhân viên 
      employees = raw_data.split("|") 
      # Dùng vòng lặp để duyệt qua từng nhân viên
      for emp in employees:
        # tách từng trường thông tin 
        parts = emp.split(";")
        # Chuẩn hóa dữ liệu 
        emp_id = parts[0].strip().upper()
        full_name = parts[1].strip().title()
        department = parts[3].strip().upper()
        phone = parts[2].strip().replace("-" , "")
        if phone.isdigit() :
          phone = "******" + phone[-4:]
        else : 
          phone = 'Invalid Format'
          
        employee_info = {
          "id": emp_id,
          "name": full_name,
          "phone": phone,
          "department": department
          }
        
        employess_list.append(employee_info)
      
      # Duyệt qua từng nhân viên trong danh sách kết quả
      for i in employess_list :
        print('-' * 30)
        print(f"Mã nhân viên: {i['id']}")
        print(f"Họ và tên: {i['name']}")
        print(f"Số điện thoại: {i['phone']}")
        print(f"Phòng ban: {i['department']}")
        
      print("=" * 30)
    case 3 : 
      if len(employess_list) == 0 :
        print("Chưa chuẩn hóa dữ liệu . Chọn chức năng 2 để chuẩn hóa")
        continue
      
      search = input('Nhập mã nhân viên cần tim: ').strip().upper()
      
      check = False 
      for i in employess_list :
        if search == i["id"] :
          print('---- NHÂN VIÊN CẦN TÌM LÀ ----')
          print(f"Mã nhân viên: {i['id']}")
          print(f"Họ và tên: {i['name']}")
          print(f"Số điện thoại: {i['phone']}")
          print(f"Phòng ban: {i['department']}")
          check = True 
          
        if check == False :
          print("Không tìm thấy nhân viên")
    case 4 :
      print("Thoát")
      break 
    case _ :
      print("Lựa chọn k hợp lệ")
      
      
# Tạo một mảng rỗng để lưu danh sách nhân viên sau khi tách . sử dụng split để tách đúng định dạng 
#  sau khi tách thành công dùng vòng for duyệt qua từng phần để tìm kiếm 

