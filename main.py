class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number: str, account_name: str):
        self.__account_number = account_number
        formatted_name = " ".join(account_name.split()).upper()
        if not formatted_name:
            raise ValueError("Tên tài khoản không được để trống")
        self.__account_name = formatted_name
        self.__balance = 0

    @property
    def account_number(self):
        return self.__account_number

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, name: str):
        if not isinstance(name, str):
            print("Lỗi: Tên tài khoản phải là một chuỗi ký tự.")
            return
        
        formatted_name = " ".join(name.split()).upper()
        if not formatted_name:
            print("Lỗi: Tên tài khoản không được để trống")
            return
            
        self.__account_name = formatted_name
        print(f"Cập nhật thành công. Tên mới: {self.__account_name}")

    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        return isinstance(account_number, str) and len(account_number) == 10 and account_number.isdigit()

    @classmethod
    def update_transaction_fee(cls, new_fee: int):
        cls.transaction_fee = new_fee

    def deposit(self, amount: int):
        if amount <= 0:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            return False
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        return True

    def withdraw(self, amount: int):
        if amount <= 0:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            return False
            
        total_deduction = amount + BankAccount.transaction_fee
        if self.__balance < total_deduction:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False
            
        self.__balance -= total_deduction
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        return True

    def display_info(self):
        print(f"Ngân hàng: {self.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.__account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def find_account(account_list, account_number):
    for acc in account_list:
        if acc.account_number == account_number:
            return acc
    return None


def main():
    accounts = []

    while True:
        print("\n===== VIETCOMMANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice in ["2", "3", "4"] and not accounts:
            print("\nHệ thống chưa có thông tin tài khoản nào")
            print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
            continue

        match choice:
            case "1":
                print("\n--- MỞ TÀI KHOẢN MỚI ---")
                while True:
                    acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
                    if BankAccount.validate_account_number(acc_num):
                        if find_account(accounts, acc_num) is not None:
                            print("Lỗi: Số tài khoản này đã tồn tại trên hệ thống!")
                            continue
                        break
                    print("Số tài khoản không hợp lệ!\nSố tài khoản phải gồm đúng 10 chữ số.")
                
                while True:
                    acc_name = input("Nhập tên chủ tài khoản: ")
                    if " ".join(acc_name.split()):
                        break
                    print("Tên tài khoản không được để trống")
                    
                new_acc = BankAccount(acc_num, acc_name)
                accounts.append(new_acc)
                print("Mở tài khoản thành công!")
                print(f"Số tài khoản: {acc_num}")
                print(f"Tên chủ tài khoản: {new_acc.account_name}")

            case "2":
                print("\n--- THÔNG TIN TÀI KHOẢN ---")
                search_num = input("Nhập số tài khoản cần xem: ").strip()
                target_acc = find_account(accounts, search_num)
                
                if target_acc:
                    target_acc.display_info()
                else:
                    print("Lỗi: Không tìm thấy tài khoản với số TK đã nhập.")

            case "3":
                print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                search_num = input("Nhập số tài khoản giao dịch: ").strip()
                target_acc = find_account(accounts, search_num)
                
                if not target_acc:
                    print("Lỗi: Không tìm thấy tài khoản với số TK đã nhập.")
                    continue
                    
                print("1. Nạp tiền")
                print("2. Rút tiền")
                sub_choice = input("Chọn loại giao dịch (1-2): ").strip()
                
                match sub_choice:
                    case "1" | "2":
                        try:
                            amount = int(input("Nhập số tiền giao dịch: "))
                            if sub_choice == "1":
                                target_acc.deposit(amount)
                            else:
                                target_acc.withdraw(amount)
                            print(f"Số dư mới: {target_acc.balance:,} VND")
                        except ValueError:
                            print("Lỗi: Số tiền phải là số nguyên hợp lệ.")
                    case _:
                        print("Lựa chọn không hợp lệ!")

            case "4":
                print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                search_num = input("Nhập số tài khoản cần đổi tên: ").strip()
                target_acc = find_account(accounts, search_num)
                
                if target_acc:
                    new_name = input("Nhập tên mới: ")
                    target_acc.account_name = new_name
                else:
                    print("Lỗi: Không tìm thấy tài khoản với số TK đã nhập.")

            case "5":
                print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
                print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
                try:
                    new_fee = int(input("Nhập phí giao dịch mới: "))
                    if new_fee < 0:
                        print("Phí giao dịch không được âm")
                        print(f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND")
                    else:
                        BankAccount.update_transaction_fee(new_fee)
                        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")
                except ValueError:
                    print("Lỗi: Mức phí phải là số nguyên.")

            case "6":
                print("\nCảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break

            case _:
                print("\nLựa chọn không hợp lệ, vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()