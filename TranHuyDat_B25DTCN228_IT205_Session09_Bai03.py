# HỆ THỐNG QUẢN LÝ ĐƠN HÀNG

# Input: lựa chọn menu (1-4), mã đơn hàng
# Output: danh sách đơn hàng + thông báo

# Chức năng:
# 1. Hiển thị danh sách
# 2. Thêm đơn hàng (strip + upper)
# 3. Xóa đơn hàng theo mã (nếu tồn tại)
# 4. Thoát chương trình

# Xử lý lỗi:
# - Menu sai → báo lỗi
# - Mã không tồn tại → báo lỗi
# - Input bẩn → chuẩn hoá strip + upper
# - Danh sách rỗng → thông báo trống

order_list = ["GE001", "GE002", "GE003"]

while True:
    print('\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====')
    print('1. Hiển thị danh sách đơn hàng')
    print('2. Thêm đơn hàng')
    print('3. Xóa đơn hàng theo mã')
    print('4. Thoát chương trình')
    print('=====================================')
    choice = input('Nhập lựa chọn của bạn (1-4): ')

    match choice:
        case '1':
            if not order_list:
                print('Đơn hàng trống')
            else:
                print('Đơn hàng hiện tại:')

                for i, order in enumerate(order_list, start=1):
                    print(f'{i}. {order}')
        
        case '2':
            new_order = input('Nhập mã đơn hàng mới: ').strip().upper()

            if not new_order:
                print('Mã đơn hàng không hợp lệ!')
            else:
                order_list.append(new_order)
                print(f'Đã thêm đơn hàng: {new_order}') 
        
        case '3':
            delete_order = input('Nhập mã đơn hàng muốn xóa: ').strip().upper()

            if delete_order in order_list:
                order_list.remove(delete_order)
                print('Đã xóa', delete_order)
            else:
                print('Không tìm thấy mã đơn hàng cần xóa!')

        case '4':
            print('Thoát chương trình')
            break
        
        case _:
            print('Lựa chọn không hợp lệ, vui lòng nhập lại!')
