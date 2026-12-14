from base_funtions import *


# Преобразует AST в готовый Python-код
def emitter(tree):
    commands = ['import runtime']



    # Генерирует команды с учётом уровня вложенности
    def generator_command(node, level=0):
        i = ' ' * level

        # Генерация объявления и присваивания переменных
        if node.kind in ('assignment', 'let'):
            expression = generator_expression(node.children[0])
            p = f'{i}{node.value} = {expression}'
            commands.append(p)

        # Генерация команды вывода
        elif node.kind == 'print':
            expression = generator_expression(node.children[0])
            p = f'{i}print({expression})'
            commands.append(p)

        # Генерация объявления функции
        elif node.kind == 'func':
            params, block = node.children
            arguments = ', '.join(param.value for param in params.children)
            commands.append(f'{i}def {node.value}({arguments}):')

            if not block.children:
                commands.append(f'{i} pass')
            else:
                for command in block.children:
                    generator_command(command, level + 1)

        # Генерация возврата значения
        elif node.kind == 'get':
            expression = generator_expression(node.children[0])
            commands.append(f'{i}return {expression}')

        # Генерация вызова функции без сохранения результата
        elif node.kind == 'call_without_name':
            expression = generator_expression(node.children[0])
            commands.append(f'{i}{expression}')

        # Генерация условной конструкции
        elif node.kind == 'if':
            for branch in node.children:

                if branch.value == 'if':
                    comp, block =branch.children
                    expression = generator_expression(comp)
                    commands.append(f'{i}if {expression}:')

                elif branch.value == 'elif':
                    comp, block = branch.children
                    expression = generator_expression(comp)
                    commands.append(f'{i}elif {expression}:')

                else:
                    block = branch.children[0]
                    commands.append(f'{i}else:')

                # Генерация команд внутри ветви
                for new_command in block.children:
                    generator_command(new_command, level + 1)

        # Генерация цикла while
        elif node.kind == 'loop':
            condition, block = node.children
            expression = generator_expression(condition)
            commands.append(f'{i}while {expression}:')

            for new_command in block.children:
                generator_command(new_command, level + 1)

        # Генерация цикла repeat
        elif node.kind == 'repeat':
            init,condition,step,block = node.children
            generator_command(init, level)
            expression = generator_expression(condition)
            commands.append(f'{i}while {expression}:')

            for new_command in block.children:
                generator_command(new_command, level + 1)

            generator_command(step, level + 1)

        # Генерация присваивания элементу массива
        elif node.kind == 'set_index':
            index = generator_expression(node.children[0].children[1])
            expression = generator_expression(node.children[1])
            array = generator_expression(node.children[0].children[0])

            commands.append(f'{i}runtime.mini_set({array}, {index}, {expression})')

    # Генерируем все команды программы
    for children in tree.children:
        generator_command(children)
    return '\n'.join(commands) + '\n'



# Преобразует узлы выражений AST в выражения на питоне
def generator_expression(node):
        if node.kind == 'number':
            return str(node.value)

        if node.kind == 'variable':
            return node.value

        # Генерация арифметических, логических операций и сравнений
        if node.kind in ('binary', 'comp', 'logic') :
            expr1 = generator_expression(node.children[0])
            expr2 = generator_expression(node.children[1])


            if node.value == 'also':
                return f'({expr1} and {expr2})'

            elif node.value == '/=':
                return f'({expr1} != {expr2})'

            else:
                return f'({expr1} {node.value} {expr2})'


        # Генерация унарных операций
        if node.kind == 'unary':
            expr1 = generator_expression(node.children[0])

            return f'({node.value}{expr1})'

        # Генерация логического отрицания
        if node.kind == 'not':
            expr1 = generator_expression(node.children[0])

            return f'({node.value} {expr1})'

        # Генерация списка Python
        if node.kind == 'array':
            elements = []

            for child in node.children:
                elements.append(generator_expression(child))

            return f"[{', '.join(elements)}]"

        # Генерация обращения к элементу массива
        if node.kind == 'index':
            array = generator_expression(node.children[0])
            index = generator_expression(node.children[1])

            return f'runtime.mini_get({array}, {index})'

        # Генерация вызова функции с аргументами
        if node.kind == 'call_func':
            arguments = []

            for child in node.children:
                arguments.append(generator_expression(child))
            name = node.value
            if name in BASE_FUNCTIONS:
                name = f'runtime.mini_{name}'
            return f'{name}({", ".join(arguments)})'