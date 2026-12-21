from quet_ve import TicketGate, make_show, normalize_ticket


def main():
    gate = TicketGate(make_show())

    while True:
        print("===== LOTTE CINEMA - SOÁT VÉ =====")
        print("1. Quét vé")
        print("2. Hoàn vé")
        print("3. Thống kê suất chiếu")
        print("4. Thoát")
        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            code = input("Mã vé: ")
            result = gate.scan(code)
            print(result)

        elif choice == "2":
            code = input("Mã vé: ")
            result = gate.refund(code)
            print(result)

        elif choice == "3":
            stats = gate.stats()
            total = len(gate.show_tickets)
            print(f"Đã vào {stats['entered']}/{total} khách")
            if stats["not_arrived"]:
                print("Vé chưa vào:")
                for code in stats["not_arrived"]:
                    print(f"  {code}: {gate.show_tickets[code]}")
            else:
                print("Không có vé chưa vào.")

        elif choice == "4":
            print(f"Tổng số khách đã vào: {gate.entered_count}")
            break

        else:
            print("Lỗi: Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
