saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]


def show_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")


def normalize_account_id(account_id):
    return account_id.strip().upper()


def find_account(account_id):
    for account in saving_accounts:
        if account["account_id"] == account_id:
            return account
    return None


def show_accounts():
    if len(saving_accounts) == 0:
        print("Danh sách sổ tiết kiệm hiện đang trống")
        return

    print("\nDanh sách sổ tiết kiệm:")

    for index, account in enumerate(saving_accounts, start=1):
        print(
            f'{index}. Mã sổ: {account["account_id"]} | '
            f'Khách hàng: {account["customer_name"]} | '
            f'Số tiền gửi: {account["balance"]:,} | '
            f'Kỳ hạn: {account["term_months"]} tháng | '
            f'Lãi suất: {account["interest_rate"]}%/năm | '
            f'Trạng thái: {account["status"]}'
        )


def open_new_account():
    account_id = normalize_account_id(input("Nhập mã sổ tiết kiệm: "))
    customer_name = input("Nhập tên khách hàng: ").strip()

    if find_account(account_id) is not None:
        print("Mã sổ tiết kiệm đã tồn tại!")
        return

    if customer_name == "":
        print("Tên khách hàng không được để trống")
        return

    try:
        balance = int(input("Nhập số tiền gửi: "))
        term_months = int(input("Nhập kỳ hạn gửi theo tháng: "))
    except ValueError:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    if balance <= 0 or term_months <= 0:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    try:
        interest_rate = float(input("Nhập lãi suất năm: "))
    except ValueError:
        print("Lãi suất không hợp lệ!")
        return

    if interest_rate <= 0:
        print("Lãi suất không hợp lệ!")
        return

    new_account = {
        "account_id": account_id,
        "customer_name": customer_name,
        "balance": balance,
        "term_months": term_months,
        "interest_rate": interest_rate,
        "status": "active"
    }

    saving_accounts.append(new_account)
    print("Mở sổ tiết kiệm mới thành công!")


def update_account():
    account_id = normalize_account_id(input("Nhập mã sổ tiết kiệm cần cập nhật: "))
    account = find_account(account_id)

    if account is None:
        print("Không tìm thấy mã sổ tiết kiệm")
        return

    if account["status"] == "closed":
        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        return

    customer_name = input("Nhập tên khách hàng mới: ").strip()

    if customer_name == "":
        print("Tên khách hàng không được để trống")
        return

    try:
        new_balance = int(input("Nhập số tiền gửi mới: "))
        new_term_months = int(input("Nhập kỳ hạn mới theo tháng: "))
    except ValueError:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    if new_balance <= 0 or new_term_months <= 0:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    try:
        new_interest_rate = float(input("Nhập lãi suất năm mới: "))
    except ValueError:
        print("Lãi suất không hợp lệ!")
        return

    if new_interest_rate <= 0:
        print("Lãi suất không hợp lệ!")
        return

    account["customer_name"] = customer_name
    account["balance"] = new_balance
    account["term_months"] = new_term_months
    account["interest_rate"] = new_interest_rate

    print("Cập nhật thông tin sổ tiết kiệm thành công!")


def close_account():
    account_id = normalize_account_id(input("Nhập mã sổ tiết kiệm cần tất toán/xóa: "))
    account = find_account(account_id)

    if account is None:
        print("Không tìm thấy mã sổ tiết kiệm")
        return

    account["status"] = "closed"
    print("Tất toán sổ tiết kiệm thành công!")


def calculate_expected_interest():
    account_id = normalize_account_id(input("Nhập mã sổ tiết kiệm cần tính lãi: "))
    account = find_account(account_id)

    if account is None:
        print("Không tìm thấy mã sổ tiết kiệm")
        return

    if account["status"] == "closed":
        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        return

    interest_money = (
        account["balance"]
        * account["interest_rate"]
        / 100
        * account["term_months"]
        / 12
    )

    total_money = account["balance"] + interest_money

    print(f"Tiền lãi dự kiến: {interest_money:,.0f} VND")
    print(f"Tổng tiền nhận khi đến hạn: {total_money:,.0f} VND")


def check_early_withdrawal():
    account_id = normalize_account_id(input("Nhập mã sổ tiết kiệm cần kiểm tra: "))
    account = find_account(account_id)

    if account is None:
        print("Không tìm thấy mã sổ tiết kiệm")
        return

    if account["status"] == "closed":
        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        return

    try:
        actual_months = int(input("Nhập số tháng thực gửi: "))
    except ValueError:
        print("Số tháng thực gửi không hợp lệ!")
        return

    if actual_months <= 0:
        print("Số tháng thực gửi không hợp lệ!")
        return

    if actual_months < account["term_months"]:
        applied_rate = 0.5
        print("Khách hàng rút trước hạn.")
    else:
        applied_rate = account["interest_rate"]
        print("Khách hàng đủ điều kiện hưởng lãi đúng hạn.")

    interest_money = account["balance"] * applied_rate / 100 * actual_months / 12
    total_money = account["balance"] + interest_money

    print(f"Lãi suất áp dụng: {applied_rate}%/năm")
    print(f"Tiền lãi thực nhận: {interest_money:,.0f} VND")
    print(f"Tổng tiền thực nhận: {total_money:,.0f} VND")


while True:
    show_menu()

    try:
        choice = int(input("Nhập lựa chọn của bạn: "))
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        continue

    if choice == 1:
        show_accounts()
    elif choice == 2:
        open_new_account()
    elif choice == 3:
        update_account()
    elif choice == 4:
        close_account()
    elif choice == 5:
        calculate_expected_interest()
    elif choice == 6:
        check_early_withdrawal()
    elif choice == 7:
        print("Thoát chương trình. Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")