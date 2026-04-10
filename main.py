from lexer import tokenize
from parser import parse
from compiler import compile_program
from vm import run

with open("examples/test1.lang") as f:
    code = f.read()

tokens = tokenize(code)
ast = parse(tokens)
bytecode = compile_program(ast)
result = run(bytecode)

print("TOKENS:", tokens)
print("BYTECODE:", bytecode)
print("RESULT:", result)
bytecode = compile_program(ast)
print(bytecode)