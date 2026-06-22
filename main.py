from abc import ABC, abstractmethod

class BaseVehicle(ABC):
    def __init__(self):
        self.__odometer = 0

    @property
    def odometer(self):
        return self.__odometer

    @abstractmethod
    def calculate_efficiency(self):
        pass

    def drive(self, distance):
        if distance <= 0:
            raise ValueError("Quãng đường phải > 0")
        self.__odometer += distance

    def __lt__(self, other):
        return self.__odometer < other.__odometer


class AutonomousFeature:
    def calculate_efficiency(self):
        return 95.0


class ElectricBus(BaseVehicle):
    def calculate_efficiency(self):
        eff = 100 - (self.odometer * 0.005)
        return eff if eff >= 50 else 50.0


class RoboBus(ElectricBus, AutonomousFeature):
    def calculate_efficiency(self):
        return (ElectricBus.calculate_efficiency(self) +
                AutonomousFeature.calculate_efficiency(self)) / 2


# --- Các class xử lý menu ---
class add_main:
    def __init__(self):
        print("----Khởi tạo xe lai RoboBus----")
        car = input("Nhập biển số xe bắt đầu từ 29A- : ") 
        self.vehicle = RoboBus()
        print("[Thành công]-Xe RoboBus đã khởi tạo thành công!")
        print("[MRO Architecture]:", " -> ". join(c.__name__ for c in RoboBus.__mro__) )


class check_add_main:
    def __init__(self, vehicle):
        if vehicle is None:
            print("Chưa có xe!")
        else:
            print("---- Giả lập vận hành phương tiện ----")
            try:
                km = float(input("Nhập số km di chuyển mới phát sinh: "))
                vehicle.drive(km)
                print("Odo:", vehicle.odometer,
                      "Hiệu suất:", vehicle.calculate_efficiency())
            except Exception as e:
                print("Lỗi:", e)


# --- Menu chính ---
def main():
    current_vehicle = None
    while True:
        print("\n1. Khởi tạo & Đăng ký xe lai RoboBus mới")
        print("2. Giả lập vận hành & Kiểm tra hiệu xuất")
        print("3. Thoát")
        choice = input("Chọn: ")

        match choice:
            case "1":
                add = add_main()
                current_vehicle = add.vehicle
            case "2":
                check_add_main(current_vehicle)
            case "3":
                break
            case _:
                print("Lựa chọn không hợp lệ")
if __name__ == "__main__":
    main()
