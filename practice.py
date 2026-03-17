def sum_third(num1, num2):
    sum=0
    num_list=[]
    for i in range(num1,num2):
        num_list.append(i)
        sum+=i
    return f"{num_list} ={sum}"

test1=sum_third(1, 11)

print(f"The list and Sum of the number from 1-10 are: {test1}\n")

def multiple(no1, no2):
    found=[]
    for i in range(no1, no2):
        if i % no1 == 0:
           found.append(i) 
    return found

print(f"Numbers divisible by 2 in the range 2-10 are: {multiple(2,10)}")
