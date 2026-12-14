from lexer import *
from parser import *
from analisator import *
from emiter import *
from subprocess import run
from sys import executable
from  loader import *

# file = open('arrays.mi').read() + '\n' + open('test.mi').read()
file = open('test.mi').read()
def print_tree(node, level=0):
    if node is not None:
        print(' ' * level + f'{node.kind}: {node.value}')

        for child in node.children:
            print_tree(child, level + 1)


tokens = tokenize(file)
# print(tokens)
# for token in tokens:
    # print(token.kind, token.value)
p = Parser(tokens)
tree = p.parse()
tree = extend_library(tree)
# print_tree(tree)
check_variables(tree)
#
pytone_code = emitter(tree)

output_file = open('output.py', 'w')
output_file.write(pytone_code)
output_file.close()
code = run([executable, 'output.py' ], capture_output=True, text=True)
print(code.stdout)
if code.stderr:
    print(code.stderr)
# print(pytone_code)
# for token in tokens:
    # print(token.kind, token.value)
