# Q1 : Print name 3 times
for i in range(3): print("kunal Gupta")

#Q2 : A func that performs a+b
def add(a,b):
    return a+b

print(add(2,5))

#Q3 : a function that takes a list and returns its largest number WITHOUT max().
def func(x):
    largest = x[0]
    for i in x:
        if i > largest:
            largest = i
    return largest

print(func([1,2,3,4,5]))

#Q4 : A function is_even(n)
def is_even(n):
    if n%2 == 0:
        return True
    else:
        return False
print(is_even(2))
print(is_even(3))

#Q5 : a function that counts vowels in a string.
vowel = ['a','e','i','o','u']
def func_v(s):
    c=0
    for i in s:
        if i in vowel:
            c+=1
    return c

print(func_v('aeiouaaa'))