def check_array(array):
    if not isinstance(array, list):
        raise TypeError('expected an array')

def check_index(array, index):
    check_array(array)

    if type(index) is not int:
        raise TypeError('expected an integer')

    if index < 1 or index > len(array):
        raise IndexError('index out of range')

    return index - 1


def mini_get(array, index):
    python_index = check_index(array, index)
    return array[python_index]

def mini_set(array, index, value):
    python_index = check_index(array, index)
    array[python_index] = value

def mini_len(array):
    check_array(array)
    return len(array)

def mini_add(array, value):
    check_array(array)
    array.append(value)

def mini_remove(array):
    check_array(array)
    if len(array) > 0:
        return array.pop()
    else:
        raise IndexError('array is empty')


