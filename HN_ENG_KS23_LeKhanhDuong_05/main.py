import csv
from typing import TypedDict
import matplotlib.pyplot as plt

# khai báo kiểu dữ liệu
class Player(TypedDict):
    player_id: str
    player_name: str
    num_of_matchs: int
    goal: int
    assist: int
    achievement_point: float
    distinction: str

# hằng số & biến toàn cục
CSV_DATA_PATH = "players_data.csv"
players: list[Player] = []

# hàm tiện ích chung
def print_menu() -> None:
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê cầu thủ theo danh hiệu")
    print("8. Vẽ biểu đồ thống kê số lượng cầu thủ theo danh hiệu")
    print("9. Lưu vào file CSV")
    print("10. Thoát")

def handle_choice() -> int:
    while True:
        choice = input("Lựa chọn của bạn: ")
        try:
            choice = int(choice)
        except ValueError:
            print("Vui lòng nhập lựa chọn hợp lệ!")
        else:
            return choice

def load_players(file_path: str) -> list[Player]:
    all_players: list[Player] = []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=";")
            for row in reader:
                if not row.get("player_id"):
                    continue
                p: Player = {
                    "player_id": row["player_id"],
                    "player_name": row["player_name"],
                    "num_of_matchs": int(row["num_of_matchs"]),
                    "goal": int(row["goal"]),
                    "assist": int(row["assist"]),
                    "achievement_point": float(row["achievement_point"]),
                    "distinction": row["distinction"],
                }
                all_players.append(p)
        return all_players

    except FileNotFoundError:
        print("Không tìm thấy file CSV. Tạo file mới...")
        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow([
                "player_id",
                "player_name",
                "num_of_matchs",
                "goal",
                "assist",
                "achievement_point",
                "distinction",
            ])
        return []

    except Exception as e:
        print("Lỗi khi đọc file dữ liệu:", e)
        return []

def is_unique_player_id(player_id: str) -> bool:
    return not any(st["player_id"] == player_id for st in players)

def input_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value == "":
            print("Không được để trống!")
        else:
            return value

def input_valid_integer(prompt: str) -> int:
    while True:
        raw = input_non_empty(prompt)
        try:
            value = int(raw)
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")
        else:
            return value

def input_valid_float(prompt: str) -> float:
    while True:
        raw = input_non_empty(prompt)
        try:
            value = float(raw)
        except ValueError:
            print("Vui lòng nhập số thực hợp lệ!")
        else:
            return value

def print_detail_player(st: Player) -> None:
    print(
        f"{st['player_id']:<12} "
        f"{st['player_name']:<25} "
        f"{st['num_of_matchs']:<6} "
        f"{st['goal']:<20} "
        f"{st['assist']:<20} "
        f"{st['achievement_point']:<25.2f} "
        f"{st['distinction']:<25}"
    )

def get_distinction_statistics() -> dict:
    stats: dict[str, int] = {}
    for pl in players:
        distinction = pl["distinction"]
        if distinction in stats:
            stats[distinction] += 1
        else:
            stats[distinction] = 1
    return stats

def save_to_csv(filename: str = CSV_DATA_PATH) -> None:
    try:
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow(
                [
                    "player_id",
                    "player_name",
                    "num_of_matchs",
                    "goal",
                    "assist",
                    "achievement_point",
                    "distinction",
                ]
            )
            for pl in players:
                writer.writerow(
                    [
                        pl["player_id"],
                        pl["player_name"],
                        pl["num_of_matchs"],
                        pl["goal"],
                        pl["assist"],
                        pl["achievement_point"],
                        pl["distinction"],
                    ]
                )
        print(f"Đã lưu dữ liệu vào file: {filename}")
    except Exception as e:
        print("Lỗi khi lưu file CSV:", e)

def calculate_achievement_and_distinction(goal: int, assist: int) -> tuple[float, str]:
    achievement_point = goal * 2 + assist
    if achievement_point > 40:
        distinction = "Vàng"
    elif achievement_point > 20:
        distinction = "Bạc"
    else:
        distinction = "Đồng"
    return achievement_point, distinction

# các hàm chức năng chính
def handle_create_player() -> None:
    while True:
        player_id = input_non_empty("Nhập ID cầu thủ: ")
        if not is_unique_player_id(player_id):
            print("ID của cầu thủ đã tồn tại, hãy nhập một id khác!")
            continue
        break

    player_name = input_non_empty("Nhập tên cầu thủ: ")

    while True:
        num_of_matchs = input_valid_integer("Nhập số trận đấu: ")
        if num_of_matchs < 0:
            print("Số trận đấu phải >= 0!")
        else:
            break

    while True:
        goal = input_valid_integer("Nhập số bàn thắng: ")
        if goal < 0:
            print("Số bàn thắng phải >= 0!")
        else:
            break

    while True:
        assist = input_valid_integer("Nhập số bàn hỗ trợ (kiến tạo): ")
        if assist < 0:
            print("Số kiến tạo phải >= 0!")
        else:
            break

    achievement_point, distinction = calculate_achievement_and_distinction(goal, assist)

    player: Player = {
        "player_id": player_id,
        "player_name": player_name,
        "num_of_matchs": num_of_matchs,
        "goal": goal,
        "assist": assist,
        "achievement_point": achievement_point,
        "distinction": distinction,
    }

    players.append(player)

    print("Thêm cầu thủ mới thành công!")
    print(
        f"{'ID':<12} {'Tên':<25} {'Trận':<6} "
        f"{'Bàn thắng':<20} {'Hỗ trợ':<20} "
        f"{'Điểm thành tích':<25} {'Danh hiệu':<25}"
    )
    print_detail_player(player)

def handle_show_players() -> None:
    if not players:
        print("Không có dữ liệu cầu thủ để hiển thị!")
        return

    print(
        f"{'ID':<12} {'Tên':<25} {'Trận':<6} "
        f"{'Bàn thắng':<20} {'Hỗ trợ':<20} "
        f"{'Điểm thành tích':<25} {'Danh hiệu':<25}"
    )
    print("-" * 130)

    for player in players:
        print_detail_player(player)
    print("-" * 130)

def handle_update_player() -> None:
    print("=== Cập nhật thông tin cầu thủ ===")
    target_id = input("Nhập ID cầu thủ cần cập nhật: ").strip()

    player = None
    for pl in players:
        if pl["player_id"] == target_id:
            player = pl
            break

    if player is None:
        print("Không tìm thấy cầu thủ!")
        return

    print(f"Tìm thấy: {player['player_name']} (ID: {player['player_id']})")

    while True:
        goal = input_valid_integer("Nhập số bàn thắng mới: ")
        if goal < 0:
            print("Số bàn thắng phải >= 0!")
        else:
            break

    while True:
        assist = input_valid_integer("Nhập số kiến tạo mới: ")
        if assist < 0:
            print("Số kiến tạo phải >= 0!")
        else:
            break

    player["goal"] = goal
    player["assist"] = assist

    achievement_point, distinction = calculate_achievement_and_distinction(goal, assist)
    player["achievement_point"] = achievement_point
    player["distinction"] = distinction

    print("Cập nhật thông tin cầu thủ thành công!")
    print(
        f"{'ID':<12} {'Tên':<25} {'Trận':<6} "
        f"{'Bàn thắng':<20} {'Hỗ trợ':<20} "
        f"{'Điểm thành tích':<25} {'Danh hiệu':<25}"
    )
    print_detail_player(player)

def handle_delete_player() -> None:
    print("=== Xóa cầu thủ ===")
    target_id = input("Nhập ID cầu thủ cần xóa: ").strip()

    index_to_delete = -1
    for idx, pl in enumerate(players):
        if pl["player_id"] == target_id:
            index_to_delete = idx
            break

    if index_to_delete == -1:
        print("Không tìm thấy cầu thủ!")
        return

    player = players[index_to_delete]
    print(f"Tìm thấy: {player['player_id']} - {player['player_name']}")

    while True:
        confirm = input("Bạn có chắc chắn muốn xóa? (y/n): ").strip().lower()
        if confirm == "y":
            del players[index_to_delete]
            print("Xóa cầu thủ thành công!")
            return
        elif confirm == "n":
            print("Đã hủy thao tác xóa.")
            return
        else:
            print("Vui lòng nhập 'y' hoặc 'n'!")

def handle_search_player() -> None:
    print("=== Tìm kiếm cầu thủ ===")
    keyword = input("Nhập ID hoặc tên cầu thủ: ").strip().lower()

    if keyword == "":
        print("Vui lòng nhập từ khóa tìm kiếm!")
        return

    results: list[Player] = []
    for pl in players:
        if pl["player_id"].lower() == keyword or keyword in pl["player_name"].lower():
            results.append(pl)

    if not results:
        print("Không tìm thấy cầu thủ nào phù hợp!")
        return

    print(f"Tìm thấy {len(results)} cầu thủ:\n")
    print(
        f"{'ID':<12} {'Tên':<25} {'Trận':<6} "
        f"{'Bàn thắng':<20} {'Hỗ trợ':<20} "
        f"{'Điểm thành tích':<25} {'Danh hiệu':<25}"
    )
    print("-" * 130)
    for pl in results:
        print_detail_player(pl)
    print("-" * 130)

def handle_sort_players() -> None:
    while True:
        print("=== Sắp xếp danh sách cầu thủ ===")
        print("1. Sắp xếp theo điểm thành tích (giảm dần)")
        print("2. Sắp xếp theo số bàn thắng (giảm dần)")
        print("3. Quay lại menu")
        choice = input("Lựa chọn của bạn: ").strip()

        if choice == "1":
            sorted_list = sorted(
                players, key=lambda pl: pl["achievement_point"], reverse=True
            )
            print("\n=== Danh sách cầu thủ sắp xếp theo điểm thành tích (giảm dần) ===\n")
        elif choice == "2":
            sorted_list = sorted(players, key=lambda pl: pl["goal"], reverse=True)
            print("\n=== Danh sách cầu thủ sắp xếp theo số bàn thắng (giảm dần) ===\n")
        elif choice == "3":
            print("Quay lại menu chính...")
            return
        else:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại!")
            continue

        print(
            f"{'ID':<12} {'Tên':<25} {'Trận':<6} "
            f"{'Bàn thắng':<20} {'Hỗ trợ':<20} "
            f"{'Điểm thành tích':<25} {'Danh hiệu':<25}"
        )
        print("-" * 130)
        for pl in sorted_list:
            print_detail_player(pl)
        print("-" * 130)

def handle_statistic_players() -> None:
    print("=== Thống kê cầu thủ theo danh hiệu ===")
    stats = get_distinction_statistics()
    print(f"{'Danh hiệu':<30} {'Số lượng':<10}")
    print("-" * 45)
    for distinction, count in stats.items():
        print(f"{distinction:<30} {count:<10}")
    print("-" * 45)

def handle_show_statistic_chart() -> None:
    print("=== Vẽ biểu đồ thống kê danh hiệu ===")
    stats = get_distinction_statistics()

    if not stats or all(count == 0 for count in stats.values()):
        print("Không có dữ liệu để vẽ biểu đồ!")
        return

    labels = list(stats.keys())
    values = list(stats.values())

    filtered_data = [(label, value) for label, value in zip(labels, values) if value > 0]
    if not filtered_data:
        print("Không có dữ liệu để vẽ biểu đồ!")
        return

    labels, values = zip(*filtered_data)

    plt.figure(figsize=(10, 8))
    plt.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
    plt.title("Phân bổ cầu thủ theo danh hiệu")
    plt.axis("equal")
    plt.show()

def handle_save_players() -> None:
    print("=== Lưu dữ liệu vào file CSV ===")
    while True:
        confirm = input("Bạn có chắc chắn muốn lưu dữ liệu vào CSV? (y/n): ").strip().lower()
        if confirm == "y":
            save_to_csv()
            return
        elif confirm == "n":
            print("Đã hủy lưu file CSV.")
            return
        else:
            print("Vui lòng nhập 'y' hoặc 'n'!")

def handle_exit() -> None:
    print("=== Thoát chương trình ===")
    print("Đang tự động lưu dữ liệu vào file CSV trước khi thoát...")
    save_to_csv()
    print("Tạm biệt! Hẹn gặp lại!")
    exit(0)

# main
players = load_players(CSV_DATA_PATH)

while True:
    print_menu()
    choice = handle_choice()

    match choice:
        case 1:
            handle_show_players()
        case 2:
            handle_create_player()
        case 3:
            handle_update_player()
        case 4:
            handle_delete_player()
        case 5:
            handle_search_player()
        case 6:
            handle_sort_players()
        case 7:
            handle_statistic_players()
        case 8:
            handle_show_statistic_chart()
        case 9:
            handle_save_players()
        case 10:
            handle_exit()
        case _:
            print("Vui lòng nhập lựa chọn hợp lệ")
