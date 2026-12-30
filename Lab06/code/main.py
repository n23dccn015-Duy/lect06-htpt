"""Lab 06 — mô phỏng Gifford quorum với một client ghi tuần tự."""
import argparse


def validate_quorum(n, nr, nw):
    """Mỗi replica có đúng một phiếu."""
    if any(type(v) is not int for v in (n, nr, nw)) or not (1 <= nr <= n and 1 <= nw <= n):
        raise ValueError("N, NR, NW phải là số nguyên và 1 ≤ NR, NW ≤ N")
    errors = []
    if nr + nw <= n:
        errors.append("NR + NW phải lớn hơn N")
    if 2 * nw <= n:
        errors.append("NW phải lớn hơn N/2")
    if errors:
        raise ValueError(". ".join(errors))


class QuorumStore:
    """Mỗi nút giữ các cặp (phiên bản, giá trị) trong bộ nhớ riêng."""

    def __init__(self, n, nr, nw):
        validate_quorum(n, nr, nw)
        self.nr = nr
        self.nw = nw
        self.replicas = {i: {} for i in range(1, n + 1)}
        self.offline = set()
        self.version = 0

    def _voters(self, count, reverse=False):
        # Đọc từ cuối danh sách để minh họa trường hợp giao nhau ít nhất.
        order = reversed(self.replicas) if reverse else self.replicas
        voters = [i for i in order if i not in self.offline]
        if len(voters) < count:
            raise ConnectionError(f"chỉ còn {len(voters)}/{count} phiếu cần thiết")
        return voters[:count]

    def write(self, key, value):
        voters = self._voters(self.nw)
        self.version += 1
        for node in voters:
            self.replicas[node][key] = (self.version, value)
        print(f"WRITE {key} = {value} (v{self.version}) → ACK {voters}")

    def read(self, key):
        voters = self._voters(self.nr, reverse=True)
        replies = {i: self.replicas[i].get(key, (0, None)) for i in voters}
        version, value = max(replies.values(), key=lambda entry: entry[0])
        versions = ', '.join(f'S{i}=v{entry[0]}' for i, entry in replies.items())
        print(f"READ  {key} [{versions}] → {value} (v{version})")
        return value


def demonstrate(label, n, nr, nw, failures):
    store = QuorumStore(n, nr, nw)
    print(f"\n{label} | N={n}, NR={nr}, NW={nw}")
    print(f"NR + NW = {nr + nw} > {n}, 2 × NW = {2 * nw} > {n}")
    print(f"Đọc chịu được {n - nr} nút lỗi. Ghi chịu được {n - nw} nút lỗi.")
    store.write("profile", "An")
    if store.read("profile") != "An":
        raise RuntimeError("Sai giá trị sau lần ghi đầu tiên")
    store.offline.update(range(1, failures + 1))
    print(f"Dừng các nút {sorted(store.offline)}")
    try:
        store.write("profile", "Bình")
    except ConnectionError as error:
        print(f"WRITE bị từ chối vì {error}")
    try:
        store.read("profile")
    except ConnectionError as error:
        print(f"READ bị từ chối vì {error}")
    store.offline.clear()
    expected = "Bình" if n - failures >= nw else "An"
    print("Khởi động lại các nút, giữ dữ liệu cũ.")
    if store.read("profile") != expected:
        raise RuntimeError("Giá trị sau phục hồi khác lần ghi thành công gần nhất")


def main():
    parser = argparse.ArgumentParser(description="Kiểm tra cấu hình Gifford quorum")
    parser.add_argument("--n", type=int, default=5, help="Tổng số replica")
    parser.add_argument("--nr", type=int, help="Ngưỡng đọc")
    parser.add_argument("--nw", type=int, help="Ngưỡng ghi")
    parser.add_argument("--fail", type=int, default=0, help="Số nút dừng sau lần ghi đầu")
    args = parser.parse_args()
    if args.nr is not None or args.nw is not None or args.n != 5 or args.fail:
        if args.nr is None or args.nw is None:
            parser.error("Hãy nhập cả --nr và --nw")
        if not 0 <= args.fail <= args.n:
            parser.error("Số nút lỗi phải từ 0 đến N")
        try:
            demonstrate("Tùy chọn", args.n, args.nr, args.nw, args.fail)
        except ValueError as error:
            parser.error(str(error))
        return

    demonstrate("Thiên về đọc", 5, 1, 5, 1)
    demonstrate("Cân bằng", 5, 3, 3, 2)
    demonstrate("Thiên về ghi", 5, 5, 3, 2)
    demonstrate("Mất đa số", 5, 3, 3, 3)
    for nr, nw in [(2, 2), (2, 3), (4, 2)]:
        try:
            validate_quorum(5, nr, nw)
        except ValueError as error:
            print(f"\nTừ chối N=5, NR={nr}, NW={nw}. {error}")
        else:
            raise RuntimeError("Đã chấp nhận cấu hình sai")
    print("\nHoàn thành Lab 06.")


if __name__ == "__main__":
    main()
