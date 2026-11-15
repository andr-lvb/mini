# Получает токены из лексера и хранит информацию об отдельных токенах
class Token:
    def __init__(self, kind, value):
        self.kind = kind # тип
        self.value = value # значение



# Класс для постоения ast, каждый узел может содержать "детей"
class Node:
    def __init__(self, kind, value, children=None):
        self.kind = kind # тип
        self.value = value # значение

        # Если "дети" не переданны, создаем список
        self.children = children if children is not None else []
