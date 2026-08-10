import random

''' otp verification'''
def verify():
    otp=""
    for i in range(6):
        otp+=str(random.randint(0,9))
    return otp
print(verify())


''' Peak Index In Mountain Array...'''
# n=int(input("entera number: "))
# arr= list(map(int,input("enter array: ").split()))

# peak=arr.index(max(arr))
# print(peak)

# asc= set(arr[:peak])
# print(asc)
# desc = set(arr[peak+1:])
# print(desc)

# common = asc & desc
# print(common)
# if common:
#     print(max(common))
# else:
#     print(-1)


# a=[2,3,4]
# common= set(a) | {3,1,2}
# print(common)

# a=15,54,11,11,34
# for i in set(a):
#     print (i,end=" ")

