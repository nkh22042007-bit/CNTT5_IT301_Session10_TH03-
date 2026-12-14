"""Nghiep vu kiem tra va quan ly mau in hoa don Sapo."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Iterable, Optional, TypeVar

T = TypeVar("T")


@dataclass
class Node(Generic[T]):
    """Nut cua ngan xep lien ket."""

    data: T
    next: Optional["Node[T]"] = None


class LinkedStack(Generic[T]):
    """Ngan xep LIFO cai dat bang danh sach lien ket don."""

    def __init__(self) -> None:
        self._top: Optional[Node[T]] = None
        self._size = 0

    def push(self, value: T) -> None:
        self._top = Node(value, self._top)
        self._size += 1

    def pop(self) -> T:
        if self._top is None:
            raise IndexError("pop from empty stack")
        value = self._top.data
        self._top = self._top.next
        self._size -= 1
        return value

    def peek(self) -> T:
        if self._top is None:
            raise IndexError("peek from empty stack")
        return self._top.data

    def is_empty(self) -> bool:
        return self._top is None

    def __len__(self) -> int:
        return self._size


def clean(text: str) -> str:
    """Bo khoang trang o hai dau chuoi; khong thay doi noi dung ben trong."""
    if not isinstance(text, str):
        raise TypeError("Mẫu in phải là chuỗi")
    return text.strip()


def make_templates() -> list[str]:
    """Tra ve ba mau in vi du, bao gom ngoac nam trong chuoi nhay kep."""
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}',
    ]


_OPEN_TO_CLOSE = {"{": "}", "[": "]", "(": ")"}
_CLOSE_TO_OPEN = {value: key for key, value in _OPEN_TO_CLOSE.items()}


def check_template(template: str) -> tuple[bool, str]:
    """Kiem tra ngoac va nhay kep trong mau in.

    Returns:
        (True, "") neu hop le.
        (False, thong_bao) neu sai. Vi tri tinh tu 1 tren chuoi da strip().

    Cac thong bao loi:
      - Vị trí N: dấu ']' không có dấu mở tương ứng
      - Vị trí N: dấu ']' không khớp với '(' ở vị trí M
      - Vị trí N: dấu nháy kép chưa được đóng
      - Vị trí N: dấu '{' chưa được đóng
    """
    text = clean(template)
    if not text:
        return False, "Mẫu in không được để trống"
    if len(text) > 200:
        return False, "Mẫu in không được vượt quá 200 ký tự"

    stack: LinkedStack[tuple[str, int]] = LinkedStack()
    quote_position: Optional[int] = None

    for index, char in enumerate(text, start=1):
        # Khi ở trong chuỗi nháy kép, mọi dấu ngoặc đều là văn bản thuần.
        if char == '"':
            if quote_position is None:
                quote_position = index
            else:
                quote_position = None
            continue

        if quote_position is not None:
            continue

        if char in _OPEN_TO_CLOSE:
            stack.push((char, index))
        elif char in _CLOSE_TO_OPEN:
            if stack.is_empty():
                return False, f"Vị trí {index}: dấu '{char}' không có dấu mở tương ứng"

            opening, opening_position = stack.peek()
            if _OPEN_TO_CLOSE[opening] != char:
                return (
                    False,
                    f"Vị trí {index}: dấu '{char}' không khớp với "
                    f"'{opening}' ở vị trí {opening_position}",
                )
            stack.pop()

    # Nháy kép chưa đóng làm phần còn lại của mẫu vẫn được xem là chữ nguyên văn.
    if quote_position is not None:
        return False, f"Vị trí {quote_position}: dấu nháy kép chưa được đóng"

    if not stack.is_empty():
        opening, opening_position = stack.peek()
        return False, f"Vị trí {opening_position}: dấu '{opening}' chưa được đóng"

    return True, ""


def add_template(templates: list[str], template: str) -> tuple[bool, str]:
    """Chi them mau hop le; tra ve (thanh_cong, thong_bao)."""
    text = clean(template)
    is_valid, error = check_template(text)
    if not is_valid:
        return False, error
    templates.append(text)
    return True, "Đã thêm mẫu in"
