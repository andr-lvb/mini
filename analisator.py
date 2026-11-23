def check_variables(tree):
    # Множество всех обьявленных переменных
    variables = set()

    # Проверка переменных внутри выражений
    def check_expression(node):

        # Если встретили, переменную прверяем была ли она обьявленна
        if node.kind == 'variable' and node.value not in variables:
            raise NameError(f'Variable "{node.value}" is not declared') # если да - кидаем ошибку

        # Проверяем детей
        for child in node.children:
            check_expression(child)


    # Проверка команд внутри блока
    def check_block(node):
        for statement in node.children:

            check_statement(statement)


    # Проверка отдельной команды
    def check_statement(node):

        # Объявление переменной.
        if node.kind == 'let':

            if node.value in variables:
                raise NameError(f'Variable "{node.value}" is already declared')

            # Проверяем выражение
            check_expression(node.children[0])

            # После проверки объявляем переменную
            variables.add(node.value)


        # Присваивание
        elif node.kind == 'assignment':

            if node.value not in variables:
                raise NameError(f'Variable "{node.value}" is not declared')

            # Проверяем выражение
            check_expression(node.children[0])

        elif node.kind == 'set_index':

            check_expression(node.children[0])
            check_expression(node.children[1])




        # Вывод
        elif node.kind == 'print':

            check_expression(node.children[0])


        #
        elif node.kind == 'if':

            for branch in node.children:

                # Ветка if или elif (else if).
                if branch.value in ('if','elif', 'else if'):

                    # Проверяем условие
                    check_expression(branch.children[0])

                    # Проверяем команды внутри блока
                    check_block(branch.children[1])

                # Ветка else
                elif branch.value == 'else':

                    # Проверяем команды внутри блока
                    check_block(branch.children[0])

        elif node.kind == 'loop':
            condition, block = node.children

            check_expression(condition)
            check_block(block)


        elif node.kind == 'repeat':
            init, condition, step, block = node.children

            check_statement(init)
            check_expression(condition)

            check_block(block)
            check_statement(step)


    # Проверяем все команды
    for node in tree.children:
        check_statement(node)

