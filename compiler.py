from ast_nodes import *

def compile_node(node):
    if isinstance(node, Number):
        return [("PUSH", node.value)]

    elif isinstance(node, Var):
        return [("LOAD", node.name)]

    elif isinstance(node, BinOp):
        op_map = {
            "PLUS": "ADD",
            "MINUS": "SUB",   # added support
            "MUL": "MUL",     # future use
            "DIV": "DIV"
        }

        return (
            compile_node(node.left) +
            compile_node(node.right) +
            [(op_map[node.op], None)]
        )

    elif isinstance(node, Assign):
        return (
            compile_node(node.value) +
            [("STORE", node.name)]
        )

    else:
        raise Exception(f"Unknown node type: {type(node)}")


def compile_program(nodes):
    bytecode = []

    for node in nodes:
        bytecode.extend(compile_node(node))

    return bytecode