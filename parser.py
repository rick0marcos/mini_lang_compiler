from ast_nodes import *

def parse(tokens):
    i = 0
    statements = []

    while i < len(tokens):
        if tokens[i][0] == 'IDENT':
            name = tokens[i][1]
            i += 2  # skip IDENT and =

            left_token = tokens[i]
            i += 1

            op_token = tokens[i]
            i += 1

            right_token = tokens[i]
            i += 1

            # handle numbers or variables
            left = Number(left_token[1]) if left_token[0] == 'NUMBER' else Var(left_token[1])
            right = Number(right_token[1]) if right_token[0] == 'NUMBER' else Var(right_token[1])

            node = Assign(name, BinOp(left, op_token[0], right))
            statements.append(node)

        else:
            i += 1

    return statements