x=1
while x==1 :
     try :
          a=float(input("enter a number.  "))
     except :
          print("uh oh not a number ")
          continue 
     b=str(input("enter a operator .   "))
     allowed_op=["*","%","**","^","+","-","/","//"]
     if b not in allowed_op :
          print("uh oh not a operator ")
          continue 
     try :
        c=float(input("enter a number .  "))
     except : 
          print("uh oh not a number .")
          continue 
     if b == "*" :
        print(a*c)
     elif b == "/":
        if c!= 0 :
            print(a/c)
        else :
            print (" nahh not zero ")
     elif b=="^" :
        print(a**c)
     elif b== "**" :
        print(a**c)
     elif b== "%" :
        print(a%c)
     elif b== "+" :
        print(a+c)
     elif b== "-" :
        print(a-b)
     elif b=="//" :
        print(a//b)
    

