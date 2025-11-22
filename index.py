def fun1(n):
    return n*(n+1)/2

print(fun1(4))
#For function1, the algorithm goes like this
#

def fun2(n):
    sum=0

    for i in range(1, n+1):
        sum+=i
    return sum


print(fun2(4))
# for function2 the algorithm goes like
#           1+2+3+4

def fun3(n):
    sum=0

    for i in range(1, n+1):

        for j in range(i, i+1):

            sum+=1

        return sum
    
print(fun3(4))
# For function 3 the algorithm goes like htis
# 1+ (1+1) + (1+1+1) +(1+1+1+1)=10
