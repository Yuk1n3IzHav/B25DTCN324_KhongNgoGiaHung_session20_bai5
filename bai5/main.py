import logging

logging.basicConfig(
    filename="fantasy_league.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

players = [
    {
        "player_id": "T101",
        "name": "Faker",
        "market_value": 5000,
        "fan_tokens": 1500,
        "match_points": 0,
        "form_multiplier": 1.0
    },
    {
        "player_id": "GEN01",
        "name": "Chovy",
        "market_value": 4800,
        "fan_tokens": 800,
        "match_points": 500,
        "form_multiplier": 1.2
    },
    {
        "player_id": "DRX01",
        "name": "Deft",
        "market_value": 3000,
        "fan_tokens": 0,
        "match_points": 0,
        "form_multiplier": 0.8
    }
]


def find_player_by_id(
    players: list,
    player_id: str
) -> int:
    """
    Tìm vị trí tuyển thủ theo ID.

    Args:
        players (list): Danh sách tuyển thủ.
        player_id (str): Mã tuyển thủ.

    Returns:
        int: Index hoặc -1.
    """
    player_id = player_id.strip().upper()

    for index, player in enumerate(players):
        if player.get("player_id", "").upper() == player_id:
            return index

    return -1


def calc_actual_withdrawal(
    withdraw_amount: int
) -> float:
    """
    Tính token thực nhận sau phí 10%.

    Args:
        withdraw_amount (int): Token rút.

    Returns:
        float
    """
    if withdraw_amount < 0:
        raise ValueError(
            "Withdraw amount cannot be negative."
        )

    return withdraw_amount * 0.9


def display_market(
    players: list
) -> None:
    """
    Hiển thị sàn giao dịch.
    """
    if not players:
        print(
            "Sàn giao dịch hiện chưa có "
            "tuyển thủ nào."
        )
        return

    print(
        "\n--- SÀN GIAO DỊCH TUYỂN THỦ ---"
    )

    print(
        f"{'ID':<10} | "
        f"{'Tên':<15} | "
        f"{'Giá trị':<10} | "
        f"{'Token':<10} | "
        f"{'Điểm':<10} | "
        f"{'Hệ số':<8} | "
        f"Trạng thái"
    )

    print("-" * 100)

    for player in players:

        token = player.get(
            "fan_tokens",
            0
        )

        if token == 0:
            status = (
                "Chưa có người đầu tư"
            )
        elif token <= 1000:
            status = "Đang thu hút"
        else:
            status = "Tuyển thủ Hot"

        print(
            f"{player.get('player_id','Unknown'):<10} | "
            f"{player.get('name','Unknown'):<15} | "
            f"{player.get('market_value',0):<10,} | "
            f"{token:<10,} | "
            f"{player.get('match_points',0):<10} | "
            f"{player.get('form_multiplier',1.0):<8} | "
            f"{status}"
        )

    logging.info(
        "User viewed the player market."
    )


def invest_tokens(
    players: list
) -> None:
    """
    Đầu tư fan token.
    """
    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    player_index = find_player_by_id(
        players,
        player_id
    )

    if player_index == -1:
        print(
            "Không tìm thấy tuyển thủ!"
        )

        logging.warning(
            f"Invest failed - Player "
            f"{player_id} not found"
        )
        return

    while True:

        try:
            token_amount = int(
                input(
                    "Nhập số token muốn đầu tư: "
                )
            )

            if token_amount <= 0:
                print(
                    "Số token phải là số "
                    "nguyên dương."
                )
                continue

            break

        except ValueError:

            print(
                "Số token phải là số "
                "nguyên dương. "
                "Vui lòng nhập lại."
            )

            logging.warning(
                "Invalid token input "
                "while investing"
            )

    players[player_index][
        "fan_tokens"
    ] += token_amount

    print(
        f"Thành công: Đã đầu tư "
        f"{token_amount} token vào "
        f"tuyển thủ {player_id}."
    )

    logging.info(
        f"Invested {token_amount} "
        f"tokens into {player_id}"
    )


def withdraw_tokens(
    players: list
) -> None:
    """
    Rút token.
    """
    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    player_index = find_player_by_id(
        players,
        player_id
    )

    if player_index == -1:
        print(
            "Không tìm thấy tuyển thủ!"
        )
        return

    player = players[player_index]

    while True:

        try:
            withdraw_amount = int(
                input(
                    "Nhập số token muốn rút: "
                )
            )

            if withdraw_amount <= 0:
                print(
                    "Số token phải lớn hơn 0."
                )
                continue

            break

        except ValueError:
            print(
                "Số token phải là số."
            )

    current_tokens = player.get(
        "fan_tokens",
        0
    )

    if withdraw_amount > current_tokens:

        print(
            "Không thể rút. "
            "Số token muốn rút vượt quá "
            "số Fan Token hiện có."
        )

        logging.warning(
            "Withdraw failed - Amount "
            "exceeds current fan tokens"
        )
        return

    actual_received = (
        calc_actual_withdrawal(
            withdraw_amount
        )
    )

    player["fan_tokens"] -= withdraw_amount

    print(
        f"Phí giao dịch 10%: "
        f"{withdraw_amount * 0.1}"
    )

    print(
        f"Số token thực nhận: "
        f"{actual_received}"
    )

    logging.info(
        f"Withdrawn {withdraw_amount} "
        f"tokens from {player_id}. "
        f"Actual received: "
        f"{actual_received}"
    )


def update_form(
    players: list
) -> None:
    """
    Cập nhật hệ số phong độ.
    """
    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    player_index = find_player_by_id(
        players,
        player_id
    )

    if player_index == -1:
        print(
            "Không tìm thấy tuyển thủ!"
        )
        return

    while True:

        try:
            multiplier = float(
                input(
                    "Nhập hệ số "
                    "(0.5 - 2.5): "
                )
            )

            if (
                multiplier < 0.5
                or multiplier > 2.5
            ):
                print(
                    "Hệ số phong độ chỉ "
                    "được nằm trong khoảng "
                    "0.5 đến 2.5."
                )
                continue

            break

        except ValueError:

            print(
                "Hệ số phong độ phải "
                "là số thực."
            )

    players[player_index][
        "form_multiplier"
    ] = multiplier

    logging.info(
        f"Updated form multiplier "
        f"for {player_id} "
        f"to {multiplier}"
    )


def calculate_match_points(
    players: list
) -> None:
    """
    Chấm điểm sau trận.
    """
    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    player_index = find_player_by_id(
        players,
        player_id
    )

    if player_index == -1:
        print(
            "Không tìm thấy tuyển thủ!"
        )
        return

    while True:

        try:
            base_points = float(
                input(
                    "Nhập điểm gốc: "
                )
            )

            if base_points < 0:
                print(
                    "Điểm không được âm."
                )
                continue

            break

        except ValueError:
            print(
                "Điểm phải là số."
            )

    player = players[player_index]

    earned_points = (
        base_points
        * player.get(
            "form_multiplier",
            1.0
        )
    )

    player["match_points"] += (
        earned_points
    )

    print(
        f">> Tuyển thủ "
        f"{player['name']} nhận được "
        f"{earned_points} điểm."
    )

    print(
        f"Tổng điểm: "
        f"{player['match_points']}"
    )

    logging.info(
        f"Added {earned_points} "
        f"match points to "
        f"{player_id}"
    )


if __name__ == "__main__":

    while True:

        print(
            "\n===== HỆ THỐNG "
            "RIKKEI ESPORTS FANTASY ====="
        )

        print(
            "1. Xem Sàn Giao Dịch"
        )
        print(
            "2. Đầu tư Fan Token"
        )
        print(
            "3. Rút vốn"
        )
        print(
            "4. Biến động phong độ"
        )
        print(
            "5. Chấm điểm"
        )
        print(
            "6. Thoát hệ thống"
        )

        choice = input(
            "Chọn chức năng (1-6): "
        )

        match choice:

            case "1":
                display_market(players)

            case "2":
                invest_tokens(players)

            case "3":
                withdraw_tokens(players)

            case "4":
                update_form(players)

            case "5":
                calculate_match_points(
                    players
                )

            case "6":
                logging.info(
                    "Fantasy league "
                    "system closed."
                )

                print(
                    "Đóng hệ thống "
                    "Rikkei Esports Fantasy."
                )
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ."
                )