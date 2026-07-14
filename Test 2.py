'''
num=[i for i in range(1,51) if i%3==0]
print(num)
print(len(num))
'''

'''
words=["aaaaaaa","dd","erty","vb","tyui wertyu","ertyuiop","wertyu","h"]
res=filter(lambda x: len(x)>5,words)
print(list(res))
'''

'''
def cal_tax(*sal):
    try:
        tax=list(map(lambda x: x*0.10,sal))
        print("Tax List =",tax)
        total=sum(tax)
        return total
    except TypeError:
        print("Enter only numbers")
    except:
        print("Some Error")
print("Total Tax =",cal_tax(20000,30000,"ghj",40000))
'''

'''
cel=[5,10,20,30,40,50]
fah=list(map(lambda x:(x*9/5)+32,cel))
high_temp=list(filter(lambda x:x>100,fah))
print("Fahrenheit =", fah)
print("Above 100 =", high_temp)
'''

'''
def fibonacci(n):
    a=0
    b=1
    for i in range(n):
        yield a
        a,b=b,a+b

print("Using for loop")
for i in fibonacci(10):
    print(i)
print("Using next()")
g=fibonacci(10)
print(next(g))
print(next(g))
print(next(g))
print(next(g))
'''


