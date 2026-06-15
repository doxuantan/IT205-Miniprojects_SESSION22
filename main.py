import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

devices = [
    {
        "id": "M01",
        "location": "Mechanical Shop A",
        "old_index": 1200,
        "new_index": 4500,
        "status": "Normal"
    },
    {
        "id": "M02",
        "location": "Assembly Line B",
        "old_index": 2300,
        "new_index": 8500,
        "status": "Overload"
    }
]


def show_devices():
    if len(devices) == 0:
        print("Danh sách trống!")
        return

    print("------ DANH SÁCH THIẾT BỊ ------")
    print(f'{"ID":5} {"LOCATION":25} {"OLD":10} {"NEW":10} {"STATUS"}')

    for item in devices:
        print(
            f'{item["id"]:5} {item["location"]:25} {item["old_index"]:10} {item["new_index"]:10} {item["status"]}'
        )


def update_indices():
    code = input("Nhập mã thiết bị: ").upper()

    found = False

    for item in devices:
        if item["id"] == code:
            found = True

            while True:
                try:
                    old = int(input("Nhập chỉ số cũ: "))
                    if old < 0:
                        print("Chỉ số phải >=0")
                        continue
                    break
                except ValueError:
                    print("Phải nhập số!")

            while True:
                try:
                    new = int(input("Nhập chỉ số mới: "))
                    if new < old:
                        print("ERR-E02: Chỉ số mới phải >= chỉ số cũ")
                        continue
                    break
                except ValueError:
                    print("Phải nhập số!")

            item["old_index"] = old
            item["new_index"] = new

            logging.info("Update successful")
            print("Cập nhật thành công!")
            break

    if found == False:
        print("ERR-E01: Không tìm thấy thiết bị")


def overload_warning():
    code = input("Nhập mã thiết bị: ").upper()

    for item in devices:

        if item["id"] == code:

            if item["status"] == "Overload":
                print("ERR-E04: Thiết bị đã quá tải")
                return

            power = item["new_index"] - item["old_index"]

            if power > 5000:
                item["status"] = "Overload"
                logging.warning(
                    f'{code} overload'
                )
                print("Đã kích hoạt cảnh báo!")
            else:
                print("Thiết bị hoạt động bình thường")
            return

    print("ERR-E01: Không tìm thấy thiết bị")


def calculate_energy_financials():

    total_energy = 0

    for item in devices:
        total_energy += item["new_index"] - item["old_index"]

    total_money = total_energy * 3000

    discount = 0

    if total_energy >= 50000:
        discount = 3
        total_money = total_money * 0.97

    return total_energy, discount, total_money


def show_financial():

    energy, discount, money = calculate_energy_financials()

    print("----- BÁO CÁO -----")
    print(f'Tổng điện tiêu thụ: {energy} kWh')
    print(f'Chiết khấu: {discount}%')
    print(f'Tổng tiền: {money:,.0f} VND')


def main():

    while True:

        try:
            choice = int(input("""
========= SMART ENERGY =========
1. Xem danh sách thiết bị
2. Cập nhật chỉ số
3. Kích hoạt cảnh báo
4. Tính chi phí
5. Thoát
===============================
Chọn: """))

        except ValueError:
            print("Vui lòng nhập số!")
            continue

        match choice:

            case 1:
                show_devices()

            case 2:
                update_indices()

            case 3:
                overload_warning()

            case 4:
                show_financial()

            case 5:
                print("Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


main()