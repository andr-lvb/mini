from lexer import *
from parser import Parser

def load_library(library):
    file = open(library + '.mi', 'r')
    r = file.read()
    file.close()

    l = tokenize(r)
    return Parser(l).parse()

# def extend_library(tree):
#     children = []
#     for child in tree.children:
#         if child.kind == 'load':
#             libr = load_library(child.value)
#             children.extend(libr.children)
#         else:
#             children.append(child)
#
#     tree.children = children
#     return tree

def extend_library(tree, loaded=None, loading=None):
    children = []
    if loaded is None:
        loaded = set()
    if loading is None:
        loading = set()
    for child in tree.children:
        if child.kind == 'load':
            if child.value in loading:
                raise ImportError(f'cyclic import')
            if child.value not in loaded:
                loading.add(child.value)
                libr = load_library(child.value)
                libr = extend_library(libr, loaded, loading)
                children.extend(libr.children)
                loaded.add(child.value)
                loading.remove(child.value)


        else:
            children.append(child)

    tree.children = children
    return tree