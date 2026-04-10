def run(bytecode):
    stack = []
    variables = {}

    for instr, value in bytecode:
        if instr == "PUSH":
            stack.append(value)

        elif instr == "LOAD":
            stack.append(variables[value])

        elif instr == "STORE":
            variables[value] = stack.pop()

        elif instr == "ADD":
            b = stack.pop()
            a = stack.pop()
            stack.append(a + b)

        elif instr == "SUB":
            b = stack.pop()
            a = stack.pop()
            stack.append(a - b)

        elif instr == "MUL":
            b = stack.pop()
            a = stack.pop()
            stack.append(a * b)

        elif instr == "DIV":
            b = stack.pop()
            a = stack.pop()
            stack.append(a / b)

        else:
            raise Exception(f"Unknown instruction: {instr}")

    return variables