"""Bo kiem tra doc lap cho Sapo Print Template CLI.

Chay: python kiem_tra.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from mau_in import add_template, check_template, make_templates

BASE_DIR = Path(__file__).resolve().parent


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def test_valid_and_quotes() -> None:
    for template in make_templates():
        valid, error = check_template(template)
        assert_true(valid, f"Mẫu mặc định không hợp lệ: {template!r}; {error}")

    valid, error = check_template('"{" "}"')
    assert_true(valid and error == "", f"Ngoặc trong nháy kép phải được bỏ qua: {error}")

    valid, error = check_template("{ten_khach} [ma_don] (tong_tien)")
    assert_true(valid and error == "", f"Mẫu đủ ngoặc phải hợp lệ: {error}")


def test_mismatched_order() -> None:
    valid, error = check_template("([)]")
    assert_true(not valid, "([)] phải không hợp lệ dù số ngoặc mở/đóng cân bằng")
    assert_true("Vị trí 3" in error, f"Lỗi phải nằm ở vị trí 3: {error}")
    assert_true("'[' ở vị trí 2" in error, f"Phải chỉ ra dấu mở ở vị trí 2: {error}")

    valid, error = check_template("Giảm (10%]")
    assert_true(not valid, "Giảm (10%] phải không hợp lệ")
    assert_true(
        error == "Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6",
        f"Thông báo mismatch không đúng: {error}",
    )


def test_first_error_and_stack_top() -> None:
    valid, error = check_template("a)(")
    assert_true(not valid and "Vị trí 2" in error, f"Phải báo lỗi đóng đầu tiên: {error}")
    assert_true("không có dấu mở tương ứng" in error, f"Sai loại lỗi: {error}")

    valid, error = check_template("{[ (")
    assert_true(not valid and "Vị trí 4" in error, f"Phải báo ngoặc mở trên đỉnh stack: {error}")
    assert_true("dấu '(' chưa được đóng" in error, f"Sai ngoặc mở được báo: {error}")

    valid, error = check_template("{[(")
    assert_true(not valid and error == "Vị trí 3: dấu '(' chưa được đóng", error)


def test_quotes_and_length_boundaries() -> None:
    valid, error = check_template('"abc')
    assert_true(not valid and error == "Vị trí 1: dấu nháy kép chưa được đóng", error)

    valid, error = check_template("   ")
    assert_true(not valid and error == "Mẫu in không được để trống", error)

    valid, error = check_template("x" * 201)
    assert_true(not valid and error == "Mẫu in không được vượt quá 200 ký tự", error)

    templates = ["mẫu có sẵn"]
    added, message = add_template(templates, "a)(")
    assert_true(not added and len(templates) == 1, "Mẫu sai không được thêm")

    added, message = add_template(templates, "  {ma_don}  ")
    assert_true(added and templates[-1] == "{ma_don}", "Mẫu hợp lệ phải được strip và thêm")


def test_cli_menu_and_invalid_input() -> None:
    # Xem mẫu, thử lỗi chi tiết, thử chế độ đúng/sai, thêm mẫu sai,
    # nhập sai menu chính/phụ rồi thoát.
    user_input = "\n".join(
        [
            "1",
            "3", "2", "Tổng: {tong_tien",
            "3", "1", "Phí ship)",
            "2", "a)(",
            "x",
            "3", "9",
            "4",
            "",
        ]
    )
    result = subprocess.run(
        [sys.executable, str(BASE_DIR / "main.py")],
        input=user_input,
        text=True,
        capture_output=True,
        cwd=BASE_DIR,
        timeout=5,
        check=False,
    )
    assert_true(result.returncode == 0, f"CLI thoát bất thường: {result.stderr}")
    output = result.stdout
    expected_fragments = [
        "1. Khách: {ten_khach} - Đơn [ma_don]",
        "Vị trí 7: dấu '{' chưa được đóng",
        "Không hợp lệ",
        "Không thể thêm mẫu: Vị trí 2: dấu ')' không có dấu mở tương ứng",
        "Lựa chọn không hợp lệ",
        "Đã thoát chương trình",
    ]
    for fragment in expected_fragments:
        assert_true(fragment in output, f"CLI thiếu thông báo {fragment!r}. Output:\n{output}")


def main() -> None:
    tests = [
        test_valid_and_quotes,
        test_mismatched_order,
        test_first_error_and_stack_top,
        test_quotes_and_length_boundaries,
        test_cli_menu_and_invalid_input,
    ]
    for test in tests:
        test()
        print(f"[PASS] {test.__name__}")
    print(f"Đạt {len(tests)}/{len(tests)} nhóm kiểm tra.")


if __name__ == "__main__":
    main()
