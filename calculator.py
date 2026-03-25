"""简易计算器 - 支持加减乘除和交互式使用"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(a, op, b):
    """执行计算"""
    if op not in OPERATIONS:
        raise ValueError(f"不支持的运算符: {op}，请使用 + - * /")
    return OPERATIONS[op](a, b)


def main():
    print("=" * 30)
    print("  简易计算器")
    print("  支持: +  -  *  /")
    print("  输入 q 退出")
    print("=" * 30)

    while True:
        try:
            expr = input("\n请输入表达式 (如 3 + 5): ").strip()
            if expr.lower() == "q":
                print("再见！")
                break

            parts = expr.split()
            if len(parts) != 3:
                print("格式错误，请输入: 数字 运算符 数字")
                continue

            a, op, b = float(parts[0]), parts[1], float(parts[2])
            result = calculate(a, op, b)

            # 整数结果不显示小数点
            if result == int(result):
                result = int(result)

            print(f"  {parts[0]} {op} {parts[2]} = {result}")

        except ValueError as e:
            print(f"错误: {e}")
        except (EOFError, KeyboardInterrupt):
            print("\n再见！")
            break


if __name__ == "__main__":
    main()
