def make_route():
    return [
        "Kho Quận 1",
        "Chợ Bến Thành",
        "Nhà thờ Đức Bà",
        "Landmark 81",
        "Thảo Điền",
    ]


def check_name(name):
    return isinstance(name, str) and len(name.strip()) > 0


def insert_stop(route, pos, name):
    n = len(route)
    if not isinstance(pos, int) or isinstance(pos, bool) or pos < 1 or pos > n + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {n + 1}")
    if not check_name(name):
        raise ValueError("Tên điểm dừng không hợp lệ")

    idx = pos - 1
    route.append("")
    shifts = 0
    for i in range(n - 1, idx - 1, -1):
        route[i + 1] = route[i]
        shifts += 1
    route[idx] = name.strip()
    return shifts


def remove_stop(route, pos):
    n = len(route)
    if n == 0:
        raise ValueError("Lộ trình trống")
    if not isinstance(pos, int) or isinstance(pos, bool) or pos < 1 or pos > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    idx = pos - 1
    removed_name = route[idx]
    shifts = 0
    for i in range(idx, n - 1):
        route[i] = route[i + 1]
        shifts += 1
    route.pop()
    return removed_name, shifts


def reverse_range(route, left, right):
    swaps = 0
    while left < right:
        route[left], route[right] = route[right], route[left]
        swaps += 1
        left += 1
        right -= 1
    return swaps


def reverse_route(route):
    if len(route) <= 1:
        return 0
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    n = len(route)
    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > n:
        raise ValueError(f"Vị trí bắt đầu phải từ 1 đến {n}")
    if n <= 1 or k == 1:
        return 0

    d = k - 1
    swaps_first = reverse_range(route, 0, d - 1)
    swaps_second = reverse_range(route, d, n - 1)
    swaps_all = reverse_range(route, 0, n - 1)
    return swaps_first + swaps_second + swaps_all
