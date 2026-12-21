from quet_ve import TicketGate, make_show, normalize_ticket


def test_normalize_ticket():
    assert normalize_ticket("lt1001") == "LT1001"
    assert normalize_ticket(" LT1002 ") == "LT1002"
    assert normalize_ticket(" LT1003. ") == "LT1003."


def test_scan_valid_ticket():
    gate = TicketGate(make_show())
    result = gate.scan("LT1001")
    assert result == "Mời vào, ghế F07."
    assert gate.entered_count == 1
    assert "LT1001" in gate.scanned


def test_scan_case_insensitive():
    gate = TicketGate(make_show())
    result = gate.scan("lt1001")
    assert result == "Mời vào, ghế F07."
    assert "LT1001" in gate.scanned


def test_scan_duplicate():
    gate = TicketGate(make_show())
    gate.scan("LT1001")
    result = gate.scan("LT1001")
    assert result == "Lỗi: Vé LT1001 đã quét, ghế F07"
    assert gate.entered_count == 1  # Không tăng


def test_scan_unknown_ticket():
    gate = TicketGate(make_show())
    result = gate.scan("LT2001")
    assert result == "Lỗi: Vé không thuộc suất chiếu này: LT2001"


def test_refund_unscanned():
    gate = TicketGate(make_show())
    result = gate.refund("LT1008")
    assert result == "Đã hoàn vé LT1008."
    assert "LT1008" not in gate.show_tickets


def test_refund_scanned():
    gate = TicketGate(make_show())
    gate.scan("LT1001")
    result = gate.refund("LT1001")
    assert result == "Lỗi: Vé đã quét, không hoàn được."
    assert "LT1001" in gate.scanned


def test_refund_unknown():
    gate = TicketGate(make_show())
    result = gate.refund("LT9999")
    assert result == "Lỗi: Vé không thuộc suất chiếu này: LT9999"


def test_stats_initial():
    gate = TicketGate(make_show())
    stats = gate.stats()
    assert stats["entered"] == 0
    assert len(stats["not_arrived"]) == 8


def test_stats_after_scan():
    gate = TicketGate(make_show())
    gate.scan("LT1001")
    gate.scan("LT1003")
    stats = gate.stats()
    assert stats["entered"] == 2
    assert stats["not_arrived"] == ["LT1002", "LT1004", "LT1005", "LT1006", "LT1007", "LT1008"]


def test_stats_after_refund():
    gate = TicketGate(make_show())
    gate.refund("LT1008")
    stats = gate.stats()
    assert stats["entered"] == 0
    assert len(stats["not_arrived"]) == 7
    assert "LT1008" not in stats["not_arrived"]


def test_stats_all_scanned():
    gate = TicketGate(make_show())
    for code in gate.show_tickets:
        gate.scan(code)
    stats = gate.stats()
    assert stats["entered"] == 8
    assert stats["not_arrived"] == []


if __name__ == "__main__":
    test_normalize_ticket()
    test_scan_valid_ticket()
    test_scan_case_insensitive()
    test_scan_duplicate()
    test_scan_unknown_ticket()
    test_refund_unscanned()
    test_refund_scanned()
    test_refund_unknown()
    test_stats_initial()
    test_stats_after_scan()
    test_stats_after_refund()
    test_stats_all_scanned()
    print("12/12 test xanh")
