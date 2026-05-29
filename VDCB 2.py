# Dictionary employee gồm những key nào? "employee_id", "full_name", "department", "status"

# Vì sao dòng sau gây lỗi?
# employee_id = employee[0]
# Vì dictionary không truy cập bằng index như list.

# Dictionary có truy cập bằng index giống list không? Không.

# Muốn lấy mã nhân viên "NV001":
# employee_id = employee["employee_id"]

# Vì sao dòng sau gây lỗi? full_name = employee["name"]
# Vì dictionary không có key "name".

# Key đúng để lấy họ tên nhân viên là gì?
# "full_name"

# Vì sao dòng sau chưa cập nhật đúng trạng thái? employee["employee_status"] = "official"
# Vì key đúng là "status" chứ không phải "employee_status".

# Muốn cập nhật trạng thái nhân viên:
# employee["status"] = "official"

# Vì sao dòng sau gây lỗi? employee.append("base_salary", 15000000)
# Vì dictionary không có phương thức append().

# Dictionary có append() không? Không.

# Muốn thêm lương cơ bản:
# employee["base_salary"] = 15000000

# Vì sao dòng sau gây lỗi? del employee["team"]
# Vì dictionary không có key "team".

# Muốn xóa phòng ban dùng key nào?
# "department"

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee["employee_id"]

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)