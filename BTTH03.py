import itertools


def input_teams() -> list:
    """Yêu cầu người dùng nhập danh sách đội tuyển từ bàn phím,

    chuẩn hóa dữ liệu bằng cách xóa khoảng trắng, viết hoa
     và loại bỏ các tên đội trùng lặp (Edge Case 3).
    Returns:
        list: Danh sách các đội tuyển đã chuẩn hóa và duy nhất.
    """
    print("\n--- NHẬP DANH SÁCH ---")
    raw_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ")

    processed_teams = [team.strip().upper() for team in raw_input.split(",")]

    teams_list = []
    for team in processed_teams:
        if team and team not in teams_list:
            teams_list.append(team)

    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")
    return teams_list


def create_schedule(teams_list: list) -> list:
    """Tạo lịch thi đấu vòng tròn một lượt sử dụng itertools.combinations.

    Args:
        teams_list (list): Danh sách các đội tuyển tham gia.
    Returns:
        list: Danh sách các chuỗi trận đấu dạng 'ĐỘI A vs ĐỘI B'.
    """
    if len(teams_list) < 2:
        print("\nLỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return []

    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")

    match_pairs = list(itertools.combinations(teams_list, 2))
    match_schedule = []

    for idx, pair in enumerate(match_pairs, 1):
        match_str = f"{pair[0]} vs {pair[1]}"
        match_schedule.append(match_str)
        print(f"{idx}. {match_str}")

    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")
    return match_schedule


def generate_match_ids(match_schedule: list):
    """Tự động tạo mã trận đấu (Match ID) duy nhất dựa trên danh sách lịch đấu.

    Args:
        match_schedule (list): Danh sách các trận đấu hiện có.
    """
    if not match_schedule:
        print("\nVui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return

    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")

    for idx, match in enumerate(match_schedule, 1):
        team_a, team_b = match.split(" vs ")

        padded_team_a = f"{team_a[:3]:X<3}"
        padded_team_b = f"{team_b[:3]:X<3}"

        match_id = f"M{idx:02d}-{padded_team_a}-{padded_team_b}"

        print(f"Trận {idx} ({match}) -> ID: {match_id}")


def main():
    """Hàm khởi chạy chính của chương trình, điều hướng menu điều khiển."""
    teams_list = []
    match_schedule = []

    while True:
        print("\n============= ESPORTS MATCHMAKER =============")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Combinations)")
        print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
        print("4. Đóng hệ thống")
        print("==============================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            teams_list = input_teams()
        elif choice == "2":
            match_schedule = create_schedule(teams_list)
        elif choice == "3":
            generate_match_ids(match_schedule)
        elif choice == "4":
            print("\nĐang đóng hệ thống... Tạm biệt!")
            break
        else:
            print("\nLựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")


if __name__ == "__main__":
    main()