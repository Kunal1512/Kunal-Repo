#Q1 :  word_count(sentence) -> dict of word:count.
sen = "I am going to do it no matter what the cost is, every single day, I am Strong."
def word_count(sentence):
    c = {}

    w = sentence.split()
   # print(w)

    for i in w:
        if i in c:
            c[i] += 1
        else:
            c[i]=1

    return c

# print(word_count(sen))

#Q2 : reverse_string(s) without [::-1].

a = "Kunal"
b=""
#print(a[0])

for i in range(len(a)-1,-1,-1):
    #print(i)
    b = b+a[i]

print(b)

#Q3 : fizzbuzz(n).

def fizzbuzz(n):
    for i in range(1,n+1):
        if i %3 == 0 and i%5 == 0:
            print("FizzBuzz")
        elif i % 5 ==0:
            print("Buzz")
        elif i%3 ==0:
            print("Fizz")
        else:
            print(i)
        
fizzbuzz(15)

#Q4 : a function that takes two lists and returns items in both (no set()).

a = [1,2,2,3,4,5]
b = [2,3]
print([i for i in a if i in b]) 
    
        