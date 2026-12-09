from base_funtions import *
def check_variables(tree):
    # Проверяет объявления и использование переменных и функций
    variables = set()

    # Словарь функций с количеством их параметров
    functions = BASE_FUNCTIONS.copy()

    # Собираем объявления всех функций
    for node in tree.children:
        if node.kind == 'func':
            if node.value in functions:
                raise NameError(f'Function {node.value} is already declared')

            params = [x.value for x in node.children[0].children]
            if len(params) != len(set(params)):

                raise NameError(f'Parameters of function "{node.value}" are not unique')

            functions[node.value] = len(params)



    # Проверяет переменные и вызовы функций внутри выражений
    def check_expression(node, availible_variables):

        if node.kind == 'variable' and node.value not in availible_variables:
            raise NameError(f'Variable "{node.value}" is not declared')

        # Проверяет существование функции и количество её аргументов
        if node.kind == 'call_func':

            if node.value not in functions:
                raise NameError(f'Function "{node.value}" is not declared')

            if len(node.children) != functions[node.value]:
                raise NameError(f'len variables is not equal to function "{node.value}"')

        # Проверяем все дочерние узлы выражения
        for child in node.children:
            check_expression(child, availible_variables)



    # Проверяет все команды внутри блока
    def check_block(node,availible_variables, in_function):
        for statement in node.children:
            check_statement(statement,availible_variables, in_function)



    # Проверяет отдельную команду программы
    def check_statement(node,availible_variables, in_function):

        # Проверка объявления переменной
        if node.kind == 'let':
            print(node.value, availible_variables, functions)

            if node.value in availible_variables or node.value in functions:
                raise NameError(f'Variable "{node.value}" is already declared')

            check_expression(node.children[0], availible_variables)
            availible_variables.add(node.value)

        # Проверка присваивания
        elif node.kind == 'assignment':

            if node.value not in availible_variables:
                raise NameError(f'Variable "{node.value}" is not declared')

            check_expression(node.children[0], availible_variables)

        # Проверка изменения элемента массива
        elif node.kind == 'set_index':
            check_expression(node.children[0], availible_variables)
            check_expression(node.children[1], availible_variables)

        # Проверка команды вывода
        elif node.kind == 'print':
            check_expression(node.children[0], availible_variables)

        # Проверка условных конструкций
        elif node.kind == 'if':
            for branch in node.children:

                if branch.value in ('if','elif', 'else if'):
                    check_expression(branch.children[0], availible_variables)
                    check_block(branch.children[1], availible_variables, in_function)

                elif branch.value == 'else':
                    check_block(branch.children[0], availible_variables, in_function)

        # Проверка цикла loop
        elif node.kind == 'loop':
            condition, block = node.children
            check_expression(condition, availible_variables)
            check_block(block, availible_variables, in_function)

        # Проверка цикла repeat
        elif node.kind == 'repeat':
            init, condition, step, block = node.children
            check_statement(init, availible_variables, in_function)
            check_expression(condition, availible_variables)
            check_block(block, availible_variables, in_function)
            check_statement(step, availible_variables, in_function)

        # Проверка вызова функции
        elif node.kind == 'call_without_name':
            check_expression(node.children[0], availible_variables)

        # Проверка команды возврата значения
        elif node.kind == 'get':

            if not in_function:
                raise SyntaxError(f'Get outside function {node.value}')

            check_expression(node.children[0], availible_variables)

    # Второй проход: проверяем команды и тела функций
    for node in tree.children:

        if node.kind == 'func':
            params, block = node.children

            # Создаём отдельное множество локальных переменных
            local_v = set()

            for param in params.children:

                if param.value in functions:
                    raise NameError(f'Function {param.value} is already declared')

                local_v.add(param.value)

            check_block(block, local_v, True)

        else:
            check_statement(node, variables, False)