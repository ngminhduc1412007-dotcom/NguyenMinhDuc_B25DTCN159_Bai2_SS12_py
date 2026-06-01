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

while True:
    print('''
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình          
          ''')
    choice = input("Mời bạn chọn chức năng (1-7): ")
    if not choice.isdigit():
        print("Lua chon khong hop le, vui long nhap lai!")
        continue
    choice = int(choice)
    match choice:
        case 1:
            print("=== DANH SACH SO TIET KIEM ===")
            if len(saving_accounts) == 0:
                print("Danh sach so tiet kiem hien dang trong")
            else:
                for i, account in enumerate(saving_accounts):
                    print(f"{i+1}. Ma so: {account['account_id']} | Khach hang: {account['customer_name']} | So tien gui: {account['balance']} | Ky han: {account['term_months']} thang | Lai suat: {account['interest_rate']}%/nam | Trang thai: {account['status']}")
                    
        case 2:
            print("=== MO SO TIET KIEM MOI ===")
            account_id = input("Nhap ma so tiet kiem: ").strip().upper()
            customer_name = input("Nhap ten khach hang: ").strip()
            balance = input("Nhap so tien gui: ").strip()
            term_months = input("Nhap ky han gui theo thang: ").strip()
            interest_rate = input("Nhap lai suat nam: ").strip()
            if customer_name == "":
                print("Ten khach hang khong duoc de trong!")
                continue
            
            if account_id == "":
                print("Ma so tiet kiem khong duoc de trong!")
                continue

            is_exists = False
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    is_exists = True
                    break

            if is_exists:
                print("Ma so tiet kiem da ton tai!")
                continue

            if (not balance.isdigit()) or int(balance) <= 0:
                print("So tien gui khong hop le!")
                continue

            if (not term_months.isdigit()) or int(term_months) <= 0:
                print("Ky han gui khong hop le!")
                continue

            if (not interest_rate.replace(".", "", 1).isdigit()) or float(interest_rate) <= 0:
                print("Lai suat khong hop le!")
                continue

            new_account = {
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": int(balance),
                "term_months": int(term_months),
                "interest_rate": float(interest_rate),
                "status": "active"
            }
            saving_accounts.append(new_account)
            print("Mo so tiet kiem moi thanh cong!")
            
        case 3:
            print("=== CAP NHAT THONG TIN SO TIET KIEM ===")
            update_id = input("Nhap ma so tiet kiem can cap nhat: ").strip().upper()
            found = False
            for account in saving_accounts:
                if account["account_id"] == update_id:
                    found = True
                    if account["status"] != "active":
                        print("Khong the cap nhat so tiet kiem da tat toan!")
                        break
                    customer_name = input("Nhap ten khach hang moi: ").strip()
                    balance = input("Nhap so tien gui moi: ").strip()
                    term_months = input("Nhap ky han moi theo thang: ").strip()
                    interest_rate = input("Nhap lai suat nam moi: ").strip()

                    if customer_name == "":
                        print("Ten khach hang khong duoc de trong!")
                        break

                    if (not balance.isdigit()) or int(balance) <= 0:
                        print("So tien gui khong hop le!")
                        break

                    if (not term_months.isdigit()) or int(term_months) <= 0:
                        print("Ky han khong hop le!")
                        break

                    if (not interest_rate.replace(".", "", 1).isdigit()) or float(interest_rate) <= 0:
                        print("Lai suat khong hop le!")
                        break

                    account["customer_name"] = customer_name
                    account["balance"] = int(balance)
                    account["term_months"] = int(term_months)
                    account["interest_rate"] = float(interest_rate)
                    print("Cap nhat thong tin so tiet kiem thanh cong!")
                    break
            if not found:
                print("Khong tim thay ma so tiet kiem!")
                
        case 4:
            print("=== TAT TOAN SO TIET KIEM ===")
            account_id = input("Nhap ma so tiet kiem can tat toan/xoa: ").strip().upper()
            found = False
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = True
                    if account["status"] == "closed":
                        print("So tiet kiem da tat toan!")
                        break
                    account["status"] = "closed"
                    print("Tat toan so tiet kiem thanh cong!")
                    break
            if not found:
                print("Khong tim thay ma so tiet kiem!")
                
        case 5:
            print("=== TINH LAI DU KIEN KHI DEN HAN ===")
            account_id = input("Nhap ma so tiet kiem can tinh lai: ").strip().upper()
            found = False
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = True
                    if account["status"] != "active":
                        print("Khong the tinh lai cho so da tat toan!")
                        break
                    interest = (account["balance"] * (account["interest_rate"] / 100) * (account["term_months"] / 12))
                    total_receive = account["balance"] + interest
                    print(f"Ma so: {account['account_id']}")
                    print(f"Tien lai du kien: {interest}")
                    print(f"Tong tien nhan khi den han: {total_receive}")
                    break
            if not found:
                print("Khong tim thay ma so tiet kiem!")
                
        case 6:
            print("=== KIEM TRA DIEU KIEN RUT TRUOC HAN ===")
            account_id = input("Nhap ma so tiet kiem can kiem tra: ").strip().upper()
            actual_months = input("Nhap so thang thuc gui: ").strip()
            if (not actual_months.isdigit()) or int(actual_months) <= 0:
                print("So thang thuc gui khong hop le!")
                continue
            actual_months = int(actual_months)
            found = False
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = True
                    if account["status"] != "active":
                        print("Khong the kiem tra so da tat toan!")
                        break

                    if actual_months < account["term_months"]:
                        print("Khach hang rut truoc han!")
                        applied_rate = 0.5
                    else:
                        print("Khach hang du dieu kien huong lai dung han!")
                        applied_rate = account["interest_rate"]

                    interest = (account["balance"] * applied_rate / 100 * actual_months / 12)
                    total_receive = account["balance"] + interest
                    print(f"Lai suat ap dung: {applied_rate}%/nam")
                    print(f"Tien lai thuc nhan: {interest:,.0f} VND")
                    print(f"Tong tien thuc nhan: {total_receive:,.0f} VND")
                    break
            if not found:
                print("Khong tim thay ma so tiet kiem!")
                
        case 7:
            print("Thoat chuong trinh...")
            break
        
        case _:
            print("Lua chon khong hop le, vui long chon lai!")