"""control flow
1. Choose a number
2. Choose another one
3. Choose an operation
    - Options are: +, -, * or /.
    - Write 'exit' to finish.
4. Result:
- 1 again: Choose a number:
"""

calculator_play = True

operation_list = ["+", "-", "*", "/"]


def get_num_one():
    while True:
        num_one = input("Choose a number:")
        try:
            if num_one == "exit":
                return None
            else:
                num_one = int(num_one)
                return num_one
        except ValueError:
            print("숫자를 입력해주세요.")


def get_num_two():
    while True:
        num_two = input("Choose another number:")
        try:
            if num_two == "exit":
                return None
            else:
                num_two = int(num_two)
                return num_two
        except ValueError:
            print("숫자를 입력해주세요.")


def get_operation():
    while True:
        op = input(
            "Choose an operation:\n\tOptions are: + , - , * or /. \n\tWrite 'exit' to finish.\n"
        )
        if op == "exit":
            op = None
        elif op not in operation_list:
            print("없는 operation입니다.\n다시 선택해주세요.")
            continue
        return op


def calculator(num1, num2, op):
    if op == "+":
        return float(num1 + num2)
    elif op == "-":
        return float(num1 - num2)
    elif op == "*":
        return float(num1 * num2)
    elif op == "/":
        return float(num1 / num2)


while calculator_play:
    num_one = get_num_one()
    if num_one is None:
        print("EXIT")
        break

    num_two = get_num_two()
    if num_two is None:
        print("EXIT")
        break

    operation = get_operation()
    if operation is None:
        print("EXIT")
        break

    try:
        result = calculator(num1=num_one, num2=num_two, op=operation)
        print(result)
    except ZeroDivisionError:
        print("0으로 나눌 수 없습니다.")
