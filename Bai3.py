import logging
import unittest

# =========================
# CONFIG LOGGING
# =========================

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

# =========================
# DATA
# =========================

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]


def display_matches(match_list):
    """Hiển thị danh sách trận đấu."""

    logging.info("User viewed the match list.")

    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(
        f"{'Mã trận':<10}| {'Đội A':<15}| {'Đội B':<15}| {'Tỷ số':<8}| Trạng thái"
    )
    print("-" * 70)

    for match in match_list:
        try:
            print(
                f"{match['match_id']:<10}| "
                f"{match['team_a']:<15}| "
                f"{match['team_b']:<15}| "
                f"{match['score_a']}-{match['score_b']:<6}| "
                f"{match['status']}"
            )
        except KeyError as error:
            logging.error(f"Missing key: {error}")


def add_match(match_list):
    """Thêm trận đấu mới."""

    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()

    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning(
            "User tried to add a match with empty match ID."
        )
        return

    for match in match_list:
        if match["match_id"] == match_id:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(
                f"Match ID {match_id} already exists."
            )
            return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning(
            "User tried to add a match with empty team name."
        )
        return

    match_list.append({
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    })

    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    logging.info(
        f"Match {match_id} added successfully"
    )


def get_valid_score(team_name):
    """Nhập điểm hợp lệ."""

    while True:
        try:
            score = int(
                input(f"Nhập điểm {team_name}: ")
            )

            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(
                    f"Negative score input detected: {score}"
                )
                continue

            return score

        except ValueError as error:
            print(
                "Điểm số phải là số nguyên. Vui lòng nhập lại."
            )

            logging.error(
                f"Invalid score input. Error: {error}"
            )


def update_score(match_list):
    """Cập nhật tỷ số trận đấu."""

    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = input(
        "Nhập mã trận đấu cần cập nhật: "
    ).strip()

    selected_match = None

    for match in match_list:
        if match["match_id"] == match_id:
            selected_match = match
            break

    if selected_match is None:
        print(
            f"Không tìm thấy trận đấu mang mã {match_id}."
        )

        logging.warning(
            f"User tried to update non-existing match {match_id}"
        )
        return

    print(
        f"\nTrận đấu: "
        f"{selected_match['team_a']} vs "
        f"{selected_match['team_b']} "
        f"({selected_match['status']})"
    )

    score_a = get_valid_score("Đội A")
    score_b = get_valid_score("Đội B")

    selected_match["score_a"] = score_a
    selected_match["score_b"] = score_b

    if score_a == 0 and score_b == 0:

        confirm = input(
            "Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): "
        ).lower()

        if confirm == "y":
            selected_match["status"] = "Completed"
        else:
            selected_match["status"] = "Pending"

    else:
        selected_match["status"] = "Completed"

    print(
        f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}."
    )

    logging.info(
        f"Match {match_id} score updated successfully"
    )


def determine_winner(match):
    """Trả về đội thắng."""

    if match["status"] == "Pending":
        return "Not Started"

    if match["score_a"] > match["score_b"]:
        return match["team_a"]

    if match["score_b"] > match["score_a"]:
        return match["team_b"]

    return "Draw"


def generate_report(match_list):
    """Tạo báo cáo thống kê."""

    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed_count = 0

    for match in match_list:

        if match["status"] != "Completed":
            continue

        winner = determine_winner(match)

        print(
            f"{match['match_id']}: "
            f"{match['team_a']} "
            f"{match['score_a']}-{match['score_b']} "
            f"{match['team_b']} | "
            f"Kết quả: {winner}"
        )

        completed_count += 1

    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")

    print(
        f"\nTổng số trận đã hoàn thành: {completed_count}"
    )

    logging.info(
        "User generated tournament report."
    )


def main():
    """Chương trình chính."""

    while True:

        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            display_matches(matches)

        elif choice == "2":
            add_match(matches)

        elif choice == "3":
            update_score(matches)

        elif choice == "4":
            generate_report(matches)

        elif choice == "5":
            logging.info(
                "Tournament management system closed."
            )
            print("Đã thoát chương trình.")
            break

        else:
            print(
                "Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5."
            )

            logging.warning(
                "Invalid menu choice selected"
            )


# =========================
# UNIT TEST
# =========================

class TestDetermineWinner(unittest.TestCase):

    def test_team_a_wins(self):
        match = {
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 2,
            "score_b": 0,
            "status": "Completed"
        }

        self.assertEqual(
            determine_winner(match),
            "T1"
        )

    def test_draw(self):
        match = {
            "team_a": "JDG",
            "team_b": "BLG",
            "score_a": 1,
            "score_b": 1,
            "status": "Completed"
        }

        self.assertEqual(
            determine_winner(match),
            "Draw"
        )

    def test_pending_match(self):
        match = {
            "team_a": "G2",
            "team_b": "FNC",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }

        self.assertEqual(
            determine_winner(match),
            "Not Started"
        )


if __name__ == "__main__":
    main()