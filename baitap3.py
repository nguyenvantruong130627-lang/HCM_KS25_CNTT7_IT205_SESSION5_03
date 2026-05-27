number = int(input('Nhập vào số lượng phòng học cần kiểm tra: '));
if number < 0:
    print('Số lượng phòng học không hợp lệ');
    exit()


result = ""
for classroom in range(1, number+1):
    print(f'Phòng học {classroom}:')
    number_row = int(input('Nhập vào số hàng ghế của từng phòng: '));

    number_seats_row = int(input('Nhập vào số ghế trên mỗi hàng: '));

    if number_row < 0 or number_seats_row < 0:
        print('Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này');
        continue

    if number_row > 10 or number_seats_row > 10:
        print('Phòng quá lớn. Dừng nhập dữ liệu');
        break

    result += f'Phòng học {classroom}:\n'
    for i in range(1, number_row+1):
        line = ""
        for j in range(1, number_seats_row+1):
            line += "* "
        result = result + line +'\n' 

print('Kết quả')
print(result)