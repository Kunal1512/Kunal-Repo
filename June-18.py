#Q1 : a function grade(score) returning "A"/"B"/"C"/"Fail" with if/elif/else.
def grade(score):
    if score >=90:
        return "A"
    elif score >=80:
        return "B"
    elif score >=70:
        return "C"
    else:
        return "Fail"
    
print(grade(5))

#Q2 : a function that loops 1–100 and prints only multiples of 3.

# def func():
#     x = []
#     for i in range(1,101): 
#         if i%3 == 0: 
#             x.append(i)
            
#     print(x)

# func()

print([i for i in range(1,101) if i%3==0])

# for i in range(3,101,3):
#     print(i)

#Q3 : a function that takes a list of numbers and returns a new list of only the even ones 
# (use a loop, then try a list comprehension).

x=[1,2,3,4,5]
def func(x):
    return[i for i in x if i%2==0]
print(func(x))

