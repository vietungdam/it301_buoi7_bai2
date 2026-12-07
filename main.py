from lo_trinh import (
    check_name,
    insert_stop,
    make_route,
    remove_stop,
    reverse_route,
    rotate_route,
)


def print_route(route):
    if not route:
        print("Lộ trình trống.")
        return
    parts = [f"{idx}. {stop}" for idx, stop in enumerate(route, start=1)]
    print(" -> ".join(parts))


def parse_int(raw_text):
    text = raw_text.strip()
    if text.startswith("-"):
        if len(text) > 1 and text[1:].isdigit():
            return int(text)
        return None
    if text.isdigit():
        return int(text)
    return None


def main():
    route = make_route()
    while True:
        print("\n===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
        print("1. Xem lộ trình")
        print("2. Chèn điểm dừng")
        print("3. Xóa điểm dừng")
        print("4. Sắp lại lộ trình")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print_route(route)
        elif choice == "2":
            raw_pos = input("Vị trí chèn: ")
            name = input("Tên điểm dừng: ")
            pos = parse_int(raw_pos)
            max_pos = len(route) + 1
            if pos is None or pos < 1 or pos > max_pos:
                print(f"Lỗi: Vị trí phải từ 1 đến {max_pos}")
                continue
            if not check_name(name):
                print("Lỗi: Tên điểm dừng không được để trống")
                continue
            shifts = insert_stop(route, pos, name)
            print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")
        elif choice == "3":
            if not route:
                print("Lỗi: Lộ trình đang trống, không thể xóa")
                continue
            raw_pos = input("Vị trí xóa: ")
            pos = parse_int(raw_pos)
            max_pos = len(route)
            if pos is None or pos < 1 or pos > max_pos:
                print(f"Lỗi: Vị trí phải từ 1 đến {max_pos}")
                continue
            removed_name, shifts = remove_stop(route, pos)
            print(f"Đã xóa {removed_name} (dịch {shifts} điểm).")
        elif choice == "4":
            print("1. Đảo ngược lộ trình  2. Bắt đầu từ điểm thứ k")
            sub_choice = input("Chọn thao tác: ").strip()
            if sub_choice == "1":
                swaps = reverse_route(route)
                print(f"Đã đảo ngược lộ trình ({swaps} lần đổi chỗ).")
            elif sub_choice == "2":
                if not route:
                    print("Lỗi: Lộ trình đang trống")
                    continue
                raw_k = input("Bắt đầu từ điểm thứ: ")
                k = parse_int(raw_k)
                max_k = len(route)
                if k is None or k < 1 or k > max_k:
                    print(f"Lỗi: Vị trí phải từ 1 đến {max_k}")
                    continue
                swaps = rotate_route(route, k)
                print(f"Đã xoay lộ trình từ điểm {k} ({swaps} lần đổi chỗ).")
            else:
                print("Lỗi: Thao tác không hợp lệ.")
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lỗi: Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
