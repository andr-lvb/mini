# import token
#
# from models import *
#
#
# logical_operation = ['GREATER', 'LESS', 'EQUAL', 'NOTEQUAL', 'GREATEREQUAL', 'LESSEQUAL']
#
#
#
# class Parser:
#     def __init__(self, tokens):
#         self.tokens = tokens
#         self.index = 0
#
#     def current_token(self):
#         return self.tokens[self.index]
#
#     def take(self, token_type):
#         token = self.current_token()
#
#         if token.kind == token_type:
#             self.index += 1
#             return token
#         else:
#             raise SyntaxError(f'{token.kind} is not a valid token')
#
#     def parse(self):
#         children = []
#
#         while self.current_token().kind != 'EOF':
#             children.append(self.statement())
#         return Node('program', '', children)
#
#
#
#     def statement(self):
#         token = self.current_token()
#
#         if token.kind == 'LET':
#             self.take(token.kind)
#             name = self.take('VARIABLE').value
#             self.take('EQ')
#
#             expression = [self.expression()]
#
#             self.take('SEMICOLON')
#             return Node('let', name, expression)
#
#         if token.kind == 'VARIABLE':
#             name = self.take('VARIABLE').value
#             if self.current_token().kind == 'LBRACKET':
#                 f = self.call_func(name)
#                 self.take('SEMICOLON')
#                 return Node('call_without_name', '', [f])
#             if self.current_token().kind == 'LSQUARE':
#                 node = Node('variable', name)
#                 while self.current_token().kind == 'LSQUARE':
#                     self.take('LSQUARE')
#                     index = self.expression()
#                     self.take('RSQUARE')
#
#                     node = Node('index', '', [node, index])
#
#                 self.take('EQ')
#                 expression = self.expression()
#                 self.take('SEMICOLON')
#
#                 return Node('set_index', '', [node, expression])
#             self.take('EQ')
#
#             expression = [self.expression()]
#
#             self.take('SEMICOLON')
#             return Node('assignment', name, expression)
#
#         if token.kind == 'PRINT':
#             self.take('PRINT')
#
#             expression = [self.expression()]
#
#             self.take('SEMICOLON')
#             return Node('print', '', expression)
#
#         if token.kind == 'IF':
#             return self.if_statement()
#
#         if token.kind == 'LOOP':
#             return self.loop_statement()
#
#         if token.kind == 'REPEAT':
#             return self.repeat_statement()
#
#         if token.kind == 'FUNC':
#             return self.func_statement()
#
#         if token.kind == 'GET':
#             return self.get_statement()
#
#
#
#         raise SyntaxError(f'Unexpected token {token.kind} {token.value} at the beginning of statement')
#
#
#
#     def condition(self):
#         self.take('LBRACKET')
#
#         left = self.expression()
#
#         self.take('RBRACKET')
#
#         return left
#
#
#
#     def block(self):
#         self.take('FLBRACKET')
#
#         commands = []
#
#         while self.current_token().kind not in ('FRBRACKET', 'EOF'):
#             statement = self.statement()
#             commands.append(statement)
#
#         self.take('FRBRACKET')
#
#         return Node('block','' , commands)
#
#     def func_statement(self):
#         self.take('FUNC')
#
#         name = self.take('VARIABLE').value
#
#         self.take('LBRACKET')
#
#         params = []
#         if self.current_token().kind != 'RBRACKET':
#             params.append(Node('param', self.take('VARIABLE').value))
#
#             while self.current_token().kind == 'COMMA':
#
#                 self.take('COMMA')
#                 params.append(Node('param', self.take('VARIABLE').value))
#
#         self.take('RBRACKET')
#
#         block = self.block()
#         return Node('func', name, [Node('params', '', params),block])
#
#
#     def call_func(self, name):
#         self.take('LBRACKET')
#         p = []
#         if self.current_token().kind != 'RBRACKET':
#             p.append(self.expression())
#
#             while self.current_token().kind == 'COMMA':
#                 self.take('COMMA')
#                 p.append(self.expression())
#         self.take('RBRACKET')
#         return Node('call_func', name, p)
#
#
#     def get_statement(self):
#         self.take('GET')
#         s = self.expression()
#         self.take('SEMICOLON')
#         return Node('get', '', [s])
#
#     def loop_statement(self):
#         self.take('LOOP')
#
#         condition = self.condition()
#         block = self.block()
#
#         return Node('loop', '', [condition, block])
#
#
#
#     def repeat_statement(self):
#         self.take('REPEAT')
#         self.take('LBRACKET')
#
#         self.take('LET')
#         name = self.take('VARIABLE').value
#         self.take('EQ')
#         init = Node('let', name, [self.expression()])
#
#         self.take('SEMICOLON')
#
#         condition = self.expression()
#
#         self.take('SEMICOLON')
#
#         step_name = self.take('VARIABLE').value
#         self.take('EQ')
#         step = Node('assignment', step_name, [self.expression()])
#
#         self.take('RBRACKET')
#
#         block = self.block()
#
#         return Node('repeat', '', [init, condition, step, block])
#
#
#
#     def if_statement(self):
#         self.take('IF')
#
#         condition = self.condition()
#         block = self.block()
#
#         branches = [Node('branch', 'if', [condition, block])]
#
#
#         while self.current_token().kind == 'ELSE':
#             self.take('ELSE')
#
#
#             if self.current_token().kind == 'IF':
#                 self.take('IF')
#
#                 condition = self.condition()
#                 block = self.block()
#
#                 branches.append(Node('branch', 'elif', [condition, block]))
#
#             else:
#                 block = self.block()
#                 branches.append(Node('branch', 'else', [block]))
#                 break
#
#         return Node('if','', branches)
#
#
#
#     def expression(self):
#         return self.logical_or()
#
#
#
#     def logical_or(self):
#         left = self.logical_also()
#         while self.current_token().kind == 'OR':
#             operator = self.current_token()
#
#             self.take(operator.kind)
#
#             right = self.logical_also()
#             left = Node('logic', operator.value, [left,right])
#
#         return left
#
#
#
#     def logical_also(self):
#         left = self.logical_not()
#         while self.current_token().kind == 'ALSO':
#             operator = self.current_token()
#
#             self.take(operator.kind)
#
#             right = self.logical_not()
#             left = Node('logic', operator.value, [left,right])
#
#         return left
#
#
#
#     def logical_not(self):
#         if self.current_token().kind == 'NOT':
#             operator = self.current_token()
#
#             self.take(operator.kind)
#
#             return Node('not', operator.value, [self.logical_not()])
#         else:
#             return self.compare()
#
#
#
#     def compare(self):
#         left = self.addition()
#
#         while self.current_token().kind in logical_operation:
#             operator = self.current_token()
#
#             self.take(operator.kind)
#
#             right = self.addition()
#             left = Node('comp', operator.value, [left,right])
#
#         return left
#
#
#
#     def addition(self):
#         left = self.term()
#
#         while self.current_token().kind in ('PLUS', 'MINUS'):
#             operator = self.current_token()
#
#             self.take(operator.kind)
#
#             right = self.term()
#             left = Node('binary', operator.value, [left,right])
#
#         return left
#
#
#
#     def term(self):
#         left = self.unary()
#
#         while self.current_token().kind in ('MULT', 'DIV'):
#             operator = self.current_token()
#
#             self.take(operator.kind)
#
#             right = self.unary()
#             left = Node('binary', operator.value, [left,right])
#
#         return left
#
#
#
#     def unary(self):
#         if self.current_token().kind in ('PLUS', 'MINUS'):
#             operator = self.current_token()
#
#             self.take(operator.kind)
#
#             return Node('unary', operator.value, [self.unary()])
#         else:
#             return self.factor()
#
#
#
#     def factor(self):
#         token = self.current_token()
#
#         if token.kind == 'NUMBER':
#             self.take('NUMBER')
#
#             return_node =  Node('number', token.value)
#
#
#         elif token.kind == 'VARIABLE':
#             name = self.take('VARIABLE').value
#             if self.current_token().kind == 'LBRACKET':
#                 return_node = self.call_func(name)
#
#             else:
#                 return_node = Node('variable', token.value)
#
#
#         elif token.kind == 'LBRACKET':
#             self.take('LBRACKET')
#
#             return_node = self.expression()
#
#             self.take('RBRACKET')
#
#
#         elif token.kind == 'LSQUARE':
#             self.take('LSQUARE')
#             array = []
#
#             if self.current_token != 'RSQUARE':
#                 array.append(self.expression())
#
#                 while self.current_token().kind == 'COMMA':
#                     self.take('COMMA')
#
#                     array.append(self.expression())
#
#             self.take('RSQUARE')
#
#             return_node =  Node('array', '', array)
#
#
#         else:
#             raise SyntaxError(f'{token.kind} is not a valid token')
#
#         while self.current_token().kind == 'LSQUARE':
#             self.take('LSQUARE')
#             index = self.expression()
#             self.take('RSQUARE')
#
#             return_node = Node('index', '', [return_node, index])
#
#         return return_node


from models import *



# Типы токенов операций сравнения
logical_operation = ['GREATER', 'LESS', 'EQUAL', 'NOTEQUAL', 'GREATEREQUAL', 'LESSEQUAL']



class Parser:
    # Инициализация парсера и сохранение списка токенов
    def __init__(self, tokens):
        self.tokens = tokens
        self.index = 0



    # Возвращает текущий токен
    def current_token(self):
        return self.tokens[self.index]



    # Проверяет тип токена и переходит к следующему
    def take(self, token_type):
        token = self.current_token()

        if token.kind == token_type:
            self.index += 1

            return token
        else:
            raise SyntaxError(f'{token.kind} is not a valid token')



    # Обрабатывает всю программу и создаёт корневой узел
    def parse(self):
        children = []

        while self.current_token().kind != 'EOF':
            children.append(self.statement())

        return Node('program', '', children)



    # Определяет тип команды и вызывает нужную функцию
    def statement(self):
        token = self.current_token()

        # Объявление переменной
        if token.kind == 'LET':
            self.take(token.kind)
            name = self.take('VARIABLE').value
            self.take('EQ')
            expression = [self.expression()]
            self.take('SEMICOLON')

            return Node('let', name, expression)

        # Присваивание переменной
        if token.kind == 'VARIABLE':
            name = self.take('VARIABLE').value

            if self.current_token().kind == 'LBRACKET':
                f = self.call_func(name)
                self.take('SEMICOLON')

                return Node('call_without_name', '', [f])

            # Обработка присваивания элементу массива
            if self.current_token().kind == 'LSQUARE':
                node = Node('variable', name)
                while self.current_token().kind == 'LSQUARE':
                    self.take('LSQUARE')
                    index = self.expression()
                    self.take('RSQUARE')
                    node = Node('index', '', [node, index])

                self.take('EQ')
                expression = self.expression()
                self.take('SEMICOLON')

                return Node('set_index', '', [node, expression])

            # Обычное присваивание
            self.take('EQ')
            expression = [self.expression()]
            self.take('SEMICOLON')

            return Node('assignment', name, expression)

        # Команда вывода
        if token.kind == 'PRINT':
            self.take('PRINT')

            expression = [self.expression()]

            self.take('SEMICOLON')
            return Node('print', '', expression)

        # Условие
        if token.kind == 'IF':
            return self.if_statement()

        # Цикл с условием
        if token.kind == 'LOOP':
            return self.loop_statement()

        # Цикл с инициализацией и шагом
        if token.kind == 'REPEAT':
            return self.repeat_statement()

        # Объявление функции
        if token.kind == 'FUNC':
            return self.func_statement()

        # Возврат значения из функции
        if token.kind == 'GET':
            return self.get_statement()

        raise SyntaxError(f'Unexpected token {token.kind} {token.value} at the beginning of statement')



    # Обрабатывает условие в круглых скобках
    def condition(self):
        self.take('LBRACKET')
        left = self.expression()
        self.take('RBRACKET')

        return left



    # Обрабатывает блок команд в фигурных скобках
    def block(self):
        self.take('FLBRACKET')
        commands = []

        while self.current_token().kind not in ('FRBRACKET', 'EOF'):
            statement = self.statement()
            commands.append(statement)

        self.take('FRBRACKET')

        return Node('block','' , commands)



    # Разбирает объявление функции, её параметры и тело
    def func_statement(self):
        self.take('FUNC')
        name = self.take('VARIABLE').value
        self.take('LBRACKET')
        params = []

        if self.current_token().kind != 'RBRACKET':
            params.append(Node('param', self.take('VARIABLE').value))

            while self.current_token().kind == 'COMMA':

                self.take('COMMA')
                params.append(Node('param', self.take('VARIABLE').value))

        self.take('RBRACKET')
        block = self.block()

        return Node('func', name, [Node('params', '', params),block])



    # Разбирает вызов функции и её аргументы
    def call_func(self, name):
        self.take('LBRACKET')
        p = []
        if self.current_token().kind != 'RBRACKET':
            p.append(self.expression())

            while self.current_token().kind == 'COMMA':
                self.take('COMMA')
                p.append(self.expression())
        self.take('RBRACKET')
        return Node('call_func', name, p)

    # Обрабатывает возврат значения из функции
    def get_statement(self):
        self.take('GET')
        s = self.expression()
        self.take('SEMICOLON')
        return Node('get', '', [s])

    # Разбирает цикл с условием loop
    def loop_statement(self):
        self.take('LOOP')
        condition = self.condition()
        block = self.block()

        return Node('loop', '', [condition, block])



    # Разбирает цикл repeat с начальным значением, условием и шагом
    def repeat_statement(self):
        self.take('REPEAT')
        self.take('LBRACKET')
        self.take('LET')
        name = self.take('VARIABLE').value
        self.take('EQ')
        init = Node('let', name, [self.expression()])
        self.take('SEMICOLON')
        condition = self.expression()
        self.take('SEMICOLON')
        step_name = self.take('VARIABLE').value
        self.take('EQ')
        step = Node('assignment', step_name, [self.expression()])
        self.take('RBRACKET')
        block = self.block()

        return Node('repeat', '', [init, condition, step, block])

    # Разбирает ветви if, elif и else
    def if_statement(self):
        self.take('IF')

        condition = self.condition()
        block = self.block()

        branches = [Node('branch', 'if', [condition, block])]

        while self.current_token().kind == 'ELSE':
            self.take('ELSE')

            if self.current_token().kind == 'IF':
                self.take('IF')

                condition = self.condition()
                block = self.block()

                branches.append(Node('branch', 'elif', [condition, block]))

            else:
                block = self.block()
                branches.append(Node('branch', 'else', [block]))
                break

        return Node('if','', branches)



    # Запускает разбор выражения
    def expression(self):
        return self.logical_or()



    # Обрабатывает логическое (or)
    def logical_or(self):
        left = self.logical_also()
        while self.current_token().kind == 'OR':
            operator = self.current_token()
            self.take(operator.kind)
            right = self.logical_also()
            left = Node('logic', operator.value, [left,right])

        return left



    # Обрабатывает логическое (also)
    def logical_also(self):
        left = self.logical_not()
        while self.current_token().kind == 'ALSO':
            operator = self.current_token()
            self.take(operator.kind)
            right = self.logical_not()
            left = Node('logic', operator.value, [left,right])

        return left



    # Обрабатывает логическое (not)
    def logical_not(self):
        if self.current_token().kind == 'NOT':
            operator = self.current_token()
            self.take(operator.kind)

            return Node('not', operator.value, [self.logical_not()])
        else:

            return self.compare()



    # Обрабатывает операции сравнения
    def compare(self):
        left = self.addition()

        while self.current_token().kind in logical_operation:
            operator = self.current_token()
            self.take(operator.kind)
            right = self.addition()
            left = Node('comp', operator.value, [left,right])

        return left



    # Обрабатывает сложение и вычитание
    def addition(self):
        left = self.term()

        while self.current_token().kind in ('PLUS', 'MINUS'):
            operator = self.current_token()
            self.take(operator.kind)
            right = self.term()
            left = Node('binary', operator.value, [left,right])

        return left



    # Обрабатывает умножение и деление
    def term(self):
        left = self.unary()

        while self.current_token().kind in ('MULT', 'DIV'):
            operator = self.current_token()
            self.take(operator.kind)
            right = self.unary()
            left = Node('binary', operator.value, [left,right])

        return left



    # Обрабатывает унарные знаки плюс и минус
    def unary(self):
        if self.current_token().kind in ('PLUS', 'MINUS'):
            operator = self.current_token()
            self.take(operator.kind)

            return Node('unary', operator.value, [self.unary()])
        else:

            return self.factor()



    # Обрабатывает числа, переменные, массивы и вызовы функций
    def factor(self):
        token = self.current_token()

        if token.kind == 'NUMBER':
            self.take('NUMBER')
            return_node = Node('number', token.value)

        elif token.kind == 'VARIABLE':
            name = self.take('VARIABLE').value

            if self.current_token().kind == 'LBRACKET':
                return_node = self.call_func(name)

            else:
                return_node = Node('variable', token.value)

        # Обработка выражений в скобках
        elif token.kind == 'LBRACKET':
            self.take('LBRACKET')
            return_node = self.expression()
            self.take('RBRACKET')

        # Обработка массива
        elif token.kind == 'LSQUARE':
            self.take('LSQUARE')
            array = []

            if self.current_token().kind != 'RSQUARE':
                array.append(self.expression())

                while self.current_token().kind == 'COMMA':
                    self.take('COMMA')
                    array.append(self.expression())

            self.take('RSQUARE')
            return_node = Node('array', '', array)

        else:

            raise SyntaxError(f'{token.kind} is not a valid token')

        # Обрабатывает индексацию массива
        while self.current_token().kind == 'LSQUARE':
            self.take('LSQUARE')
            index = self.expression()
            self.take('RSQUARE')

            return_node = Node('index', '', [return_node, index])

        return return_node