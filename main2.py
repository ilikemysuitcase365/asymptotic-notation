names = ['Aadit', 'Bob', 'Bob.jr', 'Bob.jr.jr', 'Bob.jr.jr.jr' ]
n = len(names)
target = 'Bob'
steps = 0
for name in names:
    steps += 1
    if name == target:
        break
print('Target :', target)
print('Steps :', steps, '(worst case = n =', n, ')')
print('Big-O : O(n)')