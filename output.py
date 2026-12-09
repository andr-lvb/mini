import runtime
def max(array):
 maximum = runtime.mini_get(array, 1)
 i = 2
 while (i <= runtime.mini_len(array)):
  if (runtime.mini_get(array, i) > maximum):
   maximum = runtime.mini_get(array, i)
  i = (i + 1)
 return maximum
a = [4, 6, 7, 8]
print(max(a))
