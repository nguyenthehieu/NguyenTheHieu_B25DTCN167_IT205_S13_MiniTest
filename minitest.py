staff_list = [
    {
        'id': 100,
        'name': 'Hiếu',
        'salary': 999999
    }
]
    
id = 100

while True: 
    print("""
=== QUẢN LÝ NHÂN SỰ - STAFF MANAGER ===
1. Thêm nhân viên mới
2. Danh sách nhân viên
3. Tìm kiếm nhân viên (theo mã)
4. Xóa nhân viên khỏi hệ thống
5. Thoát chương trình
""")
    
    choice = input('Chọn chức năng: ')

    match choice:
        case '1':
            while True:
                name = input('Nhập tên nhân viên: ').strip()
                if len(name) == 0:
                    print('Tên nhân viên không được để trống')
                else:
                    break
            while True:
                salary_input = input('Nhập lương nhân viên: ').strip()
                salary = int(salary_input)
                if salary < 0:
                    print('Lương không được âm')
                else:
                    break

            id += 1
            staff_list.append({
                'id': id,
                'name': name,
                'salary': salary
            })
            print('Thêm nhân viên thành công! ID: ', id)

        case '2':
            if len(staff_list) == 0:
                print('Chưa có dữ liệu nhân sự')
            else:
                print('Danh sách nhân viên: ')
                for staff in staff_list:
                    print(f"ID: {staff['id']} | Tên: {staff['name']} | Lương: {staff['salary']}")
        case '3':
            id_search = input('Nhập ID nhân viên cần tìm: ').strip()
            staff = None
            for item in staff_list:
                if str(item['id']) == id_search:
                    staff = item
                    break
            if staff is None:
                print('Không tìm thấy nhân viên có ID: ', id_search)
            else:
                print(f"ID: {staff['id']} | Tên: {staff['name']} | Lương: {staff['salary']}")
        
        case '4':
            id_delete = input('Nhập ID nhân viên cần xóa: ').strip()
            for item in staff_list:
                if str(item['id']) == id_delete:
                    del item['id']
                    break
                if staff is None:
                    print('ID không tồn tại', id_delete)
                    
        case '5':
            print('Thoát chương trình')
            break
        
        case _:
            print('Lựa chọn không hợp lệ')
