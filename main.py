"""Giao dien dong lenh Sapo Print Template CLI."""

from __future__ import annotations

from mau_in import add_template, check_template, clean, make_templates


def show_templates(templates: list[str]) -> None:
    if not templates:
        print("Chưa có mẫu in nào")
        return
    for number, template in enumerate(templates, start=1):
        print(f"{number}. {template}")


def add_template_menu(templates: list[str]) -> None:
    raw_template = input("Mẫu in: ")
    try:
        template = clean(raw_template)
        success, message = add_template(templates, template)
    except (TypeError, ValueError) as exc:
        success, message = False, str(exc)

    if success:
        print(message)
    else:
        print(f"Không thể thêm mẫu: {message}")


def check_template_menu() -> None:
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    mode = input("Chọn cách kiểm tra: ").strip()
    if mode not in {"1", "2"}:
        print("Lựa chọn không hợp lệ")
        return

    raw_template = input("Mẫu in: ")
    try:
        template = clean(raw_template)
        is_valid, error = check_template(template)
    except (TypeError, ValueError) as exc:
        is_valid, error = False, str(exc)

    if mode == "1":
        print("Hợp lệ" if is_valid else "Không hợp lệ")
    elif is_valid:
        print("Hợp lệ")
    else:
        print(error)


def main() -> None:
    templates = make_templates()

    while True:
        print("===== SAPO - MẪU IN HÓA ĐƠN =====")
        print("1. Xem các mẫu in")
        print("2. Thêm mẫu in")
        print("3. Kiểm tra một mẫu")
        print("4. Thoát")
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            show_templates(templates)
        elif choice == "2":
            add_template_menu(templates)
        elif choice == "3":
            check_template_menu()
        elif choice == "4":
            print("Đã thoát chương trình")
            break
        else:
            print("Lựa chọn không hợp lệ")

        print()


if __name__ == "__main__":
    main()
