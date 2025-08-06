n1=int(input("enter the first speed"))
n2=int(input("enter the second speed"))
n3=int(input("enter the third speed"))
a=(n1+n2+n3)/3
print("average speed is",a)
if n1<a:
    print("the first speed is",str(a-n1),"slower than average")
if n2<a:
    print("the second speed is",str(a-n2),"slower than average")
if n3<a:
    print("the third speed is",str(a-n3),"slower than average")