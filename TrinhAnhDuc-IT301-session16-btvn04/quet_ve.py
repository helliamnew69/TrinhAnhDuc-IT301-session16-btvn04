def make_show():
    """Có sẵn: Suất chiếu mẫu với 8 vé LT1001 đến LT1008."""
    seats = ["F07", "F08", "G01", "G02", "H03", "H04", "I05", "I06"]
    return {f"LT100{i+1}": seats[i] for i in range(8)}


def normalize_ticket(code):
    """Có sẵn: Chuẩn hóa mã vé (bỏ khoảng trắng hai đầu, không phân biệt hoa thường)."""
    return code.strip().upper()


class TicketGate:
    """Hệ thống quét vé vào phòng chiếu Lotte Cinema."""

    def __init__(self, show_tickets=None):
        """show_tickets: dict mã vé -> ghế (thứ tự bán)."""
        self.show_tickets = dict(show_tickets) if show_tickets else {}
        self.scanned = set()  # Mã vé đã quét
        self.entered_count = 0  # Số khách đã vào

    def scan(self, code):
        """Quét vé. Trả về thông báo kết quả."""
        code = normalize_ticket(code)
        if code not in self.show_tickets:
            return f"Lỗi: Vé không thuộc suất chiếu này: {code}"
        if code in self.scanned:
            seat = self.show_tickets[code]
            return f"Lỗi: Vé {code} đã quét, ghế {seat}"
        self.scanned.add(code)
        self.entered_count += 1
        seat = self.show_tickets[code]
        return f"Mời vào, ghế {seat}."

    def refund(self, code):
        """Hoàn vé (chỉ vé chưa quét). Ghế được mở bán lại, vé không còn thuộc suất chiếu."""
        code = normalize_ticket(code)
        if code in self.scanned:
            return f"Lỗi: Vé đã quét, không hoàn được."
        if code not in self.show_tickets:
            return f"Lỗi: Vé không thuộc suất chiếu này: {code}"
        del self.show_tickets[code]
        return f"Đã hoàn vé {code}."

    def stats(self):
        """Thống kê suất chiếu."""
        not_arrived = [code for code in self.show_tickets if code not in self.scanned]
        return {
            "entered": self.entered_count,
            "not_arrived": not_arrived,
        }
