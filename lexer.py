from models import *


def tokenize(text):
    # Алфавит для распознавания целых чисел
    numbers = '1234567890'

    # Допустимые буквы в названиях переменных
    letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'

    # Ключевые слова языка и их типы токенов
    command = {'let': 'LET',
               'print': 'PRINT',
               'if': 'IF',
               'else': 'ELSE',
               'loop': 'LOOP',
               'also': 'ALSO',
               'or': 'OR',
               'not': 'NOT',
               'repeat': 'REPEAT',
               'func': 'FUNC',
               'get': 'GET',
               'load': 'LOAD',
    }

    # Словарь одиночных символов и их типов токенов
    symbols = {';':'SEMICOLON',
               ')':'RBRACKET',
               '(':'LBRACKET',
               '{':'FLBRACKET',
               '}':'FRBRACKET',
               '+':'PLUS',
               '-': 'MINUS',
               '*': 'MULT',
               '/': 'DIV',
               '=': 'EQ',
               '>': 'GREATER',
               '<': 'LESS',
               '[': 'LSQUARE',
               ']': 'RSQUARE',
               ',': 'COMMA'
    }

    # Словарь двухсимвольных операторов
    pair_symbols = {'==': 'EQUAL',
                    '>=': 'GREATEREQUAL',
                    '<=': 'LESSEQUAL',
                    '/=': 'NOTEQUAL'
    }

    # Список найденных токенов
    tokens = []

    # Индекс текущего символа
    i = 0

    # Перебираем исходный текст
    while i < len(text):

        symbol = text[i]
        pair = text[i:i + 2]

        # Пропускаем пробелы и переносы строк
        if symbol.isspace():
            i += 1
            continue

        # Распознаём целые числа
        if symbol in numbers:
            value = ''

            while i < len(text) and symbol in numbers:
                value = value + symbol
                i += 1

                if i < len(text):
                    symbol = text[i]

            tokens.append(Token('NUMBER', value))

        # Распознаём ключевые слова и переменные
        elif symbol in letters:
            value = ''

            while i < len(text) and ((symbol in letters) or (symbol in numbers)):
                value = value + symbol
                i += 1

                if i < len(text):
                    symbol = text[i]

            # Определяем, является ли слово командой
            if value in command:
                tokens.append(Token(command[value], value))

            else:
                tokens.append(Token('VARIABLE', value))

        # Распознаём двухсимвольные операторы
        elif pair in pair_symbols:
            tokens.append(Token(pair_symbols[pair], pair))
            i += 2

        # Распознаём одиночные символы
        elif symbol in symbols:
            tokens.append(Token(symbols[symbol], symbol))
            i += 1
            continue

        else:
            raise SyntaxError(f'Unexpected symbol "{symbol}"')

    # Добавляем токен конца программы
    tokens.append(Token('EOF', ''))

    # Возвращаем токены
    return tokens
