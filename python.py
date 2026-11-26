""""
import keyword
print (keyword.kwlist)


a=None
print(a)
a=0
print(type(a))
print(bool(a))
print(bool(0.0))
print(bool(1.8))
print(int())

a=3j+5
print(a)

a="Happy Father's Day"
print(a)
# To access F 
print(a[6])

''' List'''
my_list = [1, 2, 3, 4, 'hello', 5.6, True]
# to Extract hello from the list
print(my_list[4])
# Now H from hello 
print(my_list[4][0])

#Appened Function
my_list.append(10)
print(my_list)

#Pop Function
print(my_list.pop())
print(my_list)

'''Tuple '''
my_tuple = (1, 2, 3, 4, 'hello', 5.6, True)
print(type(my_tuple))

'''Set'''
my_set = {1, 2, 3, 4, 'hello', 5.6, True}
print(type(my_set))
print(my_set)


'''Dictionary'''
my_dict = {'a': 1, 'b':[10,20,30], 'c': 3}
print(type(my_dict))
print(my_dict)

#Adding new key-value pair
my_dict['d'] = 4
print(my_dict)

#Accesing 20 from the list in the dictionary
print(my_dict['b'][1])


'''Slicing'''
a="Hello World"
print(a[0:5])
print(a[6:11])
print(a[2:4])
print(a[2:3+1:3])

'''Index slicing'''
a="Good Morning"
print(a[7:11])
print(a[-5:-1])



a="Hello"
print(a[3:0:-1])
print(a[-2:-5:-1])
print(a[::-1])
'''lle'''


a="Good Morning"
print(a[5:12:3])
print(a[-7::3])
print(a[10] + a[7])
print(a[-1] + a[-4])

a=eval(input("Enter a number: "))
print(a,type(a))

R=int(input("Enter a number: "))
if R%2==0:
    print("Even")
else:
    print("Odd")

l=eval(input("Enter a list: "))
if len(l)==5:
    print("Yes")
else:
    print("No")

    print(chr(65))



    ch=input("Enter a character: ")
    if "A"<=ch<="Z":
        print("Uppercase")
    elif "a"<=ch<="z":
        print("Lowercase")
    else:
            print("Not an alphabet")  

            
            
username="Hero"
password="1234"
u=input("Enter username: ")
p=input("Enter password: ")
if u==username and p==password:
    print("Login successful")
else:
    print("Invalid credentials")    


i = 1
while i <= 50:
    if i % 2 == 0:
        print(i)
    i += 1


    n=int(input("Enter a number: "))
    rev=0
    while n>0:
        rev=(rev*10)+n%10
        n=n//10
    print(rev)


    l={10,20,30}
for i in l:
    print(i)

ch=input("Enter:")
for ch in ch:
    if "A"<=ch<="Z":
        print(chr(ord(ch)+32))
    elif "a"<=ch<="z":
        print(chr(ord(ch)-32))
    else:
        print("Not a letter")


s=input("Enter a string: ")
rev=""
for i in s:
    rev=i+rev
print(rev)



for i in range(1,6):
    for j in range(1,i+1):
        print(j,end="")
    print()
    
"""
 
 
 
'''a="Happy Birthday" 
print(a[-4:-7:-1]) '''

'''#Functions
#With Args and return 
def convert(s,out):
    out=""
    for i in s:
        if "A"<=i<="Z":
            out+=chr(ord(i)+32)
        elif "a"<=i<="z":
            out+=chr(ord(i)-32)
        else:
            out+=i
    return out         #Address of the output string is returned to the calling function not value

print(convert(input("Enter a string: "),'' ))'''


'''#With Args and no return 

def convert_no_return(s):
    out=""
    for i in s:
        if "A"<=i<="Z":
            out+=chr(ord(i)+32)
        elif "a"<=i<="z":
            out+=chr(ord(i)-32)
        else:
            out+=i
    print(out)
convert_no_return(input("Enter a string: "),'' )
'''
'''#Without Args and with return
def convert_no_args():
    s=input("Enter a string: ")
    out=""
    for i in s:
        if "A"<=i<="Z":
            out+=chr(ord(i)+32)
        elif "a"<=i<="z":
            out+=chr(ord(i)-32)
        else:
            out+=i
    return out
print(convert_no_args())'''

'''#Without Args and no return
def convert_no_args_no_return():
    s=input("Enter a string: ")
    out=""
    for i in s:
        if "A"<=i<="Z":
            out+=chr(ord(i)+32)
        elif "a"<=i<="z":
            out+=chr(ord(i)-32)
        else:
            out+=i
    print(out)
convert_no_args_no_return()'''


'''class college:
    name="Gopalan college of Engineering and Management"
    location="Hoodi, Bangalore"

c1=college()
print(c1.name)
print(c1.location)'''


'''class college:
    cname="gopalan college of Engineering and Management"
    cloc="Hoodi"
    cnumber=123456
s1=college()
print(s1.cname,s1.cloc)
college.cloc="Bangalore"
print(college.cloc)
print(s1.cloc)
print("Changing location wrt object")
s1.cloc="Mysore"
print(s1.cloc)
print(college.cloc)
print(s1.cnumber)'''


class college:
    def __init__(self,name,loc,number):
        self.cname=name
        self.cloc=loc
        self.cnumber=number
    def display(self):
         print("College Name:",self.cname)
         print("College Location:",self.cloc)
         print("College Number:",self.cnumber)       
s1=college("Gopalan","Hoodi",123456)
print(s1.cname,s1.cloc,s1.cnumber)
s1.display()





    