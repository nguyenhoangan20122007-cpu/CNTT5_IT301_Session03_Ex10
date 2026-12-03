def format_money(amount):
    if amount < 0:
        return "-" + format_money(-amount)
    if amount < 1000:
        return str(amount)

    leading_digits = amount // 1000
    last_group = ("000" + str(amount % 1000))[-3:]
    return format_money(leading_digits) + "." + last_group


def receipt_line(name, amount):
    clean_name = " ".join(name.split()) or "Không rõ người nhận"
    return "Chuyển tiền cho " + clean_name + ": " + format_money(amount) + "đ"


if __name__ == "__main__":
    for amount in (0, 950, 1000, 1005, 45000, 1234567, 1000005, 2500000000):
        print(format_money(amount))
    print(format_money(-1500000))
    print(receipt_line("  Nguyễn   Văn An ", 1005000))
    print(receipt_line("   ", 20000))
