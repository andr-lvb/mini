# from models import *
#
#
#
# def tokenize(text):
#
#
#
#     # Символы которые используются при создании числел
#     numbers = '1234567890'
#
#     # Допустимые символы, которые используются при создании переменных
#     letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
#
#     # Словарь команд, если слово совпадает с одним из ключей - онр получает отдельный тип токена
#     command = {'let': 'LET',
#                'print': 'PRINT',
#                'if': 'IF',
#                'else': 'ELSE',
#                'loop': 'LOOP',
#                'also': 'ALSO',
#                'or': 'OR',
#                'not': 'NOT',
#                'repeat': 'REPEAT',
#                'func': 'FUNC',
#                'get': 'GET',
#     }
#
#     # Словарь одиночных символов
#     symbols = {';':'SEMICOLON',
#                ')':'RBRACKET',
#                '(':'LBRACKET',
#                '{':'FLBRACKET',
#                '}':'FRBRACKET',
#                '+':'PLUS',
#                '-': 'MINUS',
#                '*': 'MULT',
#                '/': 'DIV',
#                '=': 'EQ',
#                '>': 'GREATER',
#                '<': 'LESS',
#                '[':  'LSQUARE',
#                ']': 'RSQUARE',
#                ',': 'COMMA'
#     }
#
#     # Двухсимвольные опрераторы
#     pair_symbols = {'==': 'EQUAL',
#                     '>=': 'GREATEREQUAL',
#                     '<=': 'LESSEQUAL',
#                     '/=': 'NOTEQUAL'
#     }
#
#
#     tokens = [] # список для токенов
#
#     i = 0 # индекс текущего символа в строке
#
#
#     # Пока индекс не вышел из текста в строке
#     while i < len(text):
#
#         symbol = text[i] # получаем теущий символ
#
#         # получаем двухсимвольный опреатор
#         pair = text[i:i + 2]
#
#         # Пропускаем пробелы, переносы строк и табуляции
#         if symbol.isspace():
#             i += 1
#             continue
#
#         # Обработка чисел (целых)
#         if symbol in numbers:
#             value = ''
#
#             while i < len(text) and symbol in numbers:
#                 value = value + symbol
#                 i += 1
#                 symbol = text[i]
#
#             tokens.append(Token('NUMBER', value))
#
#
#         # Обработка переменных и "команд"
#         elif symbol in letters:
#             value = ''
#
#             # Название может содержать буквы и цифры
#             while i < len(text) and ((symbol in letters) or (symbol in numbers)):
#                 value = value + symbol
#                 i += 1
#                 symbol = text[i]
#
#
#             # Проверяем, является ли слово командой
#             if value in command:
#                 tokens.append(Token(command[value], value)) # да - добавляем  в токен, как команду
#
#             else:
#                 tokens.append(Token('VARIABLE', value)) # нет - добавляем в токен, как переменную
#
#         # Проверяем двухстрочные операторы
#         elif pair in pair_symbols:
#             tokens.append(Token(pair_symbols[pair], pair)) # добавляем в токен, как оператор
#             i += 2 # переходим на 2 символа
#
#         elif symbol in symbols:
#             tokens.append(Token(symbols[symbol], symbol)) # добавляем в токен, как одиночный символ
#             i += 1
#             continue
#
#         else:
#             # Если символ не распознан, возвращаем ошибку
#             raise SyntaxError(f'Unexpected symbol "{symbol}"')
#
#
#     # Завершаем анализ, добавлением EOF в конец токена
#     tokens.append(Token('EOF', ''))
#
#
#     return tokens # возвращаем список токенов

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
