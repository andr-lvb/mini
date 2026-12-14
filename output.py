import runtime
def max(array):
 maximum = runtime.mini_get(array, 1)
 i = 2
 while (i <= runtime.mini_len(array)):
  if (runtime.mini_get(array, i) > maximum):
   maximum = runtime.mini_get(array, i)
  i = (i + 1)
 return maximum
def min(array):
 minimum = runtime.mini_get(array, 1)
 i = 2
 while (i <= runtime.mini_len(array)):
  if (runtime.mini_get(array, i) < minimum):
   minimum = runtime.mini_get(array, i)
  i = (i + 1)
 return minimum
def sum(array):
 total = 0
 i = 1
 while (i <= runtime.mini_len(array)):
  total = (total + runtime.mini_get(array, i))
  i = (i + 1)
 return total
def find(array, value):
 i = 1
 while (i <= runtime.mini_len(array)):
  if (runtime.mini_get(array, i) == value):
   return i
  i = (i + 1)
 return 0
def count(array, value):
 amount = 0
 i = 1
 while (i <= runtime.mini_len(array)):
  if (runtime.mini_get(array, i) == value):
   amount = (amount + 1)
  i = (i + 1)
 return amount
def swap(array, first, second):
 temp = runtime.mini_get(array, first)
 runtime.mini_set(array, first, runtime.mini_get(array, second))
 runtime.mini_set(array, second, temp)
def fill(array, value):
 i = 1
 while (i <= runtime.mini_len(array)):
  runtime.mini_set(array, i, value)
  i = (i + 1)
def copy(array):
 result = []
 i = 1
 while (i <= runtime.mini_len(array)):
  runtime.mini_add(result, runtime.mini_get(array, i))
  i = (i + 1)
 return result
def clear(array):
 while (runtime.mini_len(array) > 0):
  runtime.mini_remove(array)
def sorted(array):
 result = copy(array)
 i = 1
 while (i <= runtime.mini_len(result)):
  j = 1
  while (j <= (runtime.mini_len(result) - i)):
   if (runtime.mini_get(result, j) > runtime.mini_get(result, (j + 1))):
    swap(result, j, (j + 1))
   j = (j + 1)
  i = (i + 1)
 return result
def contains(array, value):
 if (find(array, value) != 0):
  return 1
 return 0
def average(array):
 if (runtime.mini_len(array) == 0):
  return 0
 return (sum(array) / runtime.mini_len(array))
def lastfind(array, value):
 result = 0
 i = 1
 while (i <= runtime.mini_len(array)):
  if (runtime.mini_get(array, i) == value):
   result = i
  i = (i + 1)
 return result
def issorted(array):
 i = 2
 while (i <= runtime.mini_len(array)):
  if (runtime.mini_get(array, i) < runtime.mini_get(array, (i - 1))):
   return 0
  i = (i + 1)
 return 1
def reverse(array):
 left = 1
 right = runtime.mini_len(array)
 while (left < right):
  swap(array, left, right)
  left = (left + 1)
  right = (right - 1)
def extend(array, other):
 i = 1
 while (i <= runtime.mini_len(other)):
  runtime.mini_add(array, runtime.mini_get(other, i))
  i = (i + 1)
a = [4, 5]
print(max(a))
