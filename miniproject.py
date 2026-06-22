class BaseVehicle:
    def __init__(self, odometer = 0):
        self.__odemeter = odometer

    @property
    def odemoter(self):
        return self.__odometer
    
    def calculate_efficiency(self):
        total = 100 - self.odometer * 0.005
        if total < 50:
            total = 50
        else:
            return total
        return total

    def drive(self, distance: int):
        if distance <= 0:
            print("Lỗi! Không được phép bé hơn không")
        else:
            self.__odemeter += distance
class ElectricBus(BaseVehicle):
    def __init__(self):
        pass

    def calculate_efficiency(self):
        total = 100 - self.odometer * 0.005
        if total < 50:
            total = 50
        else:
            return total
        return total

current_vehicle = None

while True:
    choice = input("""=== SMART TRANSIT MENU ===
1. Khởi tạo & Đăng ký xe lai RoboBus mới
2. Giả lập vận hành & Kiểm tra hiệu suất
>> Chọn chức năng (1-2):  """)
    
    match choice:
        case "1":
            print("=== KHỞI TẠO XE LAI ROBOBUS ===")
            plate_input = input("Nhập biển số xe (9 ký tự, bắt đầu bằng 29): ")

            check = plate_input.split("-")
            if "29" in check[0] and len(plate_input) == 9:
                print("[Thành công]: Khởi tạo phương tiện Robobus!")
                current_vehicle.append(plate_input)
            else:
                print("[Lỗi]: Biển số chưa phải bắt đầu bằng 29 và có 9 ký tự")
        case "2":
            print("=== GIẢ LẬP VẬN HÀNH PHƯƠNG TIỆN ===")
            distance_input = input("Nhập số km di chuyển mới phát sinh: ")

            distance_input = int(distance_input)
            pass
        case "3":
            print("Thoát chương trình")
            break
        case _:
            print("Lỗi! Vui lòng nhập đúng chức năng")