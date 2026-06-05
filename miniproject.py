parking_lot = []

while True:
    print("==============================================\n" \
          "        QUẢN LÝ BÃI XE - SMART PARKING        \n" \
          "==============================================\n" \
          "1. Check-in (Đăng ký xe vào)\n" \
          "2. Báo cáo tồn kho (Hiển thị danh sách)\n" \
          "3. Tìm kiếm xe (Theo biển số)\n" \
          "4. Check-out (Xử lý xe ra & Tính phí)\n" \
          "5. Thoát chương trình\n" \
          "==============================================\n")
    choice = input("Nhập lựa chọn của bạn (1-5): ")

    match choice:
        case "1":
            id = 1
            while True:
                plate = input("Nhập biển số phương tiện: ")
                if plate == "":
                    print("Chưa nhập dữ liệu. Vui lòng nhập!")
                    continue
                else:
                    isExistPlate = False
                    for index, value in enumerate(parking_lot):
                        if plate == value.get("plate"):
                            print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
                            isExistPlate = True
                            break
                break
            
            while True:
                type = input("Nhập loại xe: ")
                if type == "":
                    print("Chưa nhập dữ liệu. Vui lòng nhập!")
                    continue
                if type.isdigit() and (int(type) == 1 or int(type) == 2):
                    type = int(type)
                    break
                else:
                    print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
            
            while True:
                entry_time = input("Nhập giờ vào: ")
                if entry_time == "":
                    print("Chưa nhập dữ liệu. Vui lòng nhập!")
                    continue
                if entry_time.isdigit() and (int(entry_time) >= 0 and int(entry_time) <= 24):
                    entry_time = int(entry_time)
                    break
                else:
                    print("Giờ vào không hợp lệ!")
            
            if not isExistPlate:
                new_parking_lot = {
                    "id": id,
                    "plate": plate,
                    "type": type,
                    "entry_time": entry_time,
                    "status": "parked"
                }
                parking_lot.append(new_parking_lot)
                print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi")
                id += 1
        
        case "2":
            if parking_lot == []:
                print("[Thông báo: Bãi xe hiện đang trống!]")
            else:
                car_type = None
                print(f"{'ID':<4} | {'Biển số xe':<12} | {'Loại xe':<7} | {'Giờ vào'}")
                print("-" * 39)
                for index, value in enumerate(parking_lot):
                    if value.get("type") == 1:
                        car_type = "Xe hơi"
                    else:
                        car_type = "Xe máy"
                    print(f"{value.get("id"):<4} | {value.get("plate"):<12} | {car_type:<7} | {value.get("entry_time")}")
                print("-" * 39)
        
        case "3":
            while True:
                find_plate = input("Nhập biển số xe cần tìm: ")
                if find_plate == "":
                    print("Chưa nhập dữ liệu. Vui lòng nhập!")
                    continue
                else:
                    break
            
            isFound = False
            for index, value in enumerate(parking_lot):
                if find_plate == value.get("plate"):
                    print(f"Thông tin chi tiết: {parking_lot[index]}")
                    isFound = True
                    break
            if not isFound:
                print(f"[Lỗi]: Không tìm thấy biển số {find_plate} trong hệ thống!")

        case "4":
            while True:
                out_plate = input("Nhập biển số xe cần ra: ")
                if out_plate == "":
                    print("Chưa nhập dữ liệu. Vui lòng nhập!")
                    continue
                else:
                    break
            
            while True:
                exit_time = input("Nhập giờ ra: ")
                if exit_time == "":
                    print("Chưa nhập dữ liệu. Vui lòng nhập!")
                    continue
                if exit_time.isdigit() and (int(exit_time) >= 0 and int(exit_time) <= 24):
                    exit_time = int(exit_time)
                    break
                else:
                    print("Giờ ra không hợp lệ!")
            isExist = False
            isExitTime = True
            parking_fee = 0
            del_vehicle = None

            for index, value in enumerate(parking_lot):
                if out_plate == value.get("plate"):
                    isExist = True
                    del_vehicle = value
                    break

            if isExist:
                if exit_time < del_vehicle["entry_time"]:
                    print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                    isExitTime = False
                else:
                    parking_fee = (exit_time - del_vehicle["entry_time"]) * 5000

                if isExitTime:
                    print(f"Tổng phí phải trả: {parking_fee:,} VNĐ")
                    parking_lot.remove(del_vehicle)
                    print(f"[Thành công]: Đã xóa xe ID {del_vehicle["id"]} thành công!")
            else:
                print(f"[Lỗi]: Không tìm thấy xe với biển số {out_plate} trong bãi!")

        case "5":
            print("Thoát chương trình!")
            break
        case _:
            print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
              