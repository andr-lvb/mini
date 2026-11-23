def emitter(tree):
    commands = []


    def generator_command(node, level=0):
        i = '    ' * level
        if node.kind in ('assignment', 'let'):
            expression = generator_expression(node.children[0])
            p = f'{i}{node.value} = {expression}'
            commands.append(p)

        elif node.kind == 'print':
            expression = generator_expression(node.children[0])
            p = f'{i}print({expression})'
            commands.append(p)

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

                for new_command in block.children:
                    generator_command(new_command, level + 1)
        elif node.kind == 'loop':
            condition, block = node.children
            expression = generator_expression(condition)

            commands.append(f'{i}while {expression}:')

            for new_command in block.children:
                generator_command(new_command, level + 1)


        elif node.kind == 'repeat':
            init,condition,step,block = node.children
            generator_command(init, level)
            expression = generator_expression(condition)
            commands.append(f'{i}while {expression}:')
            for new_command in block.children:
                generator_command(new_command, level + 1)
            generator_command(step, level + 1)


        elif node.kind == 'set_index':
            index = generator_expression(node.children[0])
            expression = generator_expression(node.children[1])

            commands.append(f'{i}{index} = {expression}')



    for children in tree.children:
        generator_command(children)
    return '\n'.join(commands) + '\n'


def generator_expression(node):
        if node.kind == 'number':
            return str(node.value)

        if node.kind == 'variable':
            return node.value

        if node.kind in ('binary', 'comp', 'logic') :
            expr1 = generator_expression(node.children[0])
            expr2 = generator_expression(node.children[1])
            if node.value != 'also':
                return f'({expr1} {node.value} {expr2})'
            else:
                return f'({expr1} and {expr2})'

        if node.kind == 'unary':
            expr1 = generator_expression(node.children[0])

            return f'({node.value}{expr1})'

        if node.kind == 'not':
            expr1 = generator_expression(node.children[0])

            return f'({node.value} {expr1})'

        if node.kind == 'array':
            elements = []

            for child in node.children:
                elements.append(generator_expression(child))

            return f"[{', '.join(elements)}]"

        if node.kind == 'index':
            array = generator_expression(node.children[0])
            index = generator_expression(node.children[1])

            return f'{array}[{index}]'





