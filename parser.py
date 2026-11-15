from models import *


logical_operation = ['GREATER', 'LESS', 'EQUAL', 'NOTEQUAL', 'GREATEREQUAL', 'LESSEQUAL']



class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.index = 0

    def current_token(self):
        return self.tokens[self.index]

    def take(self, token_type):
        token = self.current_token()

        if token.kind == token_type:
            self.index += 1
            return token
        else:
            raise SyntaxError(f'{token.kind} is not a valid token')

    def parse(self):
        children = []

        while self.current_token().kind != 'EOF':
            children.append(self.statement())
        return Node('program', '', children)



    def statement(self):
        token = self.current_token()

        if token.kind == 'LET':
            self.take(token.kind)
            name = self.take('VARIABLE').value
            self.take('EQ')

            expression = [self.expression()]

            self.take('SEMICOLON')
            return Node('let', name, expression)

        if token.kind == 'VARIABLE':
            name = self.take('VARIABLE').value
            self.take('EQ')

            expression = [self.expression()]

            self.take('SEMICOLON')
            return Node('assignment', name, expression)

        if token.kind == 'PRINT':
            self.take('PRINT')

            expression = [self.expression()]

            self.take('SEMICOLON')
            return Node('print', '', expression)

        if token.kind == 'IF':
            return self.if_statement()

        if token.kind == 'LOOP':
            return self.loop_statement()

        raise SyntaxError(f'Unexpected token {token.kind} {token.value} at the beginning of statement')



    def condition(self):
        self.take('LBRACKET')

        left = self.expression()

        self.take('RBRACKET')

        return left



    def block(self):
        self.take('FLBRACKET')

        commands = []

        while self.current_token().kind not in ('FRBRACKET', 'EOF'):
            statement = self.statement()
            commands.append(statement)

        self.take('FRBRACKET')

        return Node('block','' , commands)



    def loop_statement(self):
        self.take('LOOP')

        condition = self.condition()
        block = self.block()

        return Node('loop', '', [condition, block])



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



    def expression(self):
        return self.logical_or()



    def logical_or(self):
        left = self.logical_also()
        while self.current_token().kind == 'OR':
            operator = self.current_token()

            self.take(operator.kind)

            right = self.logical_also()
            left = Node('logic', operator.value, [left,right])

        return left



    def logical_also(self):
        left = self.logical_not()
        while self.current_token().kind == 'ALSO':
            operator = self.current_token()

            self.take(operator.kind)

            right = self.logical_not()
            left = Node('logic', operator.value, [left,right])

        return left



    def logical_not(self):
        if self.current_token().kind == 'NOT':
            operator = self.current_token()

            self.take(operator.kind)

            return Node('not', operator.value, [self.logical_not()])
        else:
            return self.compare()



    def compare(self):
        left = self.addition()

        while self.current_token().kind in logical_operation:
            operator = self.current_token()

            self.take(operator.kind)

            right = self.addition()
            left = Node('comp', operator.value, [left,right])

        return left



    def addition(self):
        left = self.term()

        while self.current_token().kind in ('PLUS', 'MINUS'):
            operator = self.current_token()

            self.take(operator.kind)

            right = self.term()
            left = Node('binary', operator.value, [left,right])

        return left



    def term(self):
        left = self.unary()

        while self.current_token().kind in ('MULT', 'DIV'):
            operator = self.current_token()

            self.take(operator.kind)

            right = self.unary()
            left = Node('binary', operator.value, [left,right])

        return left



    def unary(self):
        if self.current_token().kind in ('PLUS', 'MINUS'):
            operator = self.current_token()

            self.take(operator.kind)

            return Node('unary', operator.value, [self.unary()])
        else:
            return self.factor()



    def factor(self):
        token = self.current_token()

        if token.kind == 'NUMBER':
            self.take('NUMBER')

            return Node('number', token.value)


        elif token.kind == 'VARIABLE':
            self.take('VARIABLE')

            return Node('variable', token.value)

        elif token.kind == 'LBRACKET':
            self.take('LBRACKET')

            node = self.expression()

            self.take('RBRACKET')

            return node

        else:
            raise SyntaxError(f'{token.kind} is not a valid token')
