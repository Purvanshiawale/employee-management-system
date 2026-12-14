import os
file="records.txt"

def insert():
    with open(file,"a") as f:
        empid=int((input("Enter employee ID :")))
        name=input("Enter Employee's name :")
        age=(input("Enter Employee's Age :"))
        DOJ=(input("Enter Employee's date of joining :"))
        salary=input("Enter Employee's salary:")
        contact=input("Enter Employee's contact number :")
        email=input("Enter Employee's mail ID:")

        f.write(str(empid)+"|"+name+"|"+age+"|"+DOJ+"|"+salary+"|"+contact+"|"+email+"|"+"\n")
        print("RECORD INSERTED")

def display():
    if not os.path.exists(file):
        print("FILE DOES NOT EXISTS !!")
        return
    with open(file,"r") as f:
        data=f.readlines()

    print("Employee's Details")
    for i in data:
        print(i.strip())

def search():
    with open(file,"r") as f:
        data=f.readlines()
    empid=input("Enter the employee ID to search : ")
    found=False
    for i in data:
        a=i.strip().split("|")
        if a[0]==empid:
            print("Record Found !!")
            print(i.strip())
            found=True
            break

    if not found:
        print("Record Not Found !!")

def update():
    with open(file,"r") as f:
        data=f.readlines()

    empid=input("Enter the employee ID to update data :")
    found=False

    with open(file,"w") as f:
        for i in data:
             a=i.strip().split("|")
             
             if a[0]==empid:
                name=input("Enter Employee's name :")
                age=(input("Enter Employee's age :"))
                DOJ=(input("Enter Employee's date of joining :"))
                salary=input("Enter Employee's salary :")
                contact=input("Enter Employee's contact number :")
                email=input("Enter Employee's mail ID:")
                
                f.write(empid+"|"+name+"|"+age+"|"+DOJ+"|"+salary+"|"+contact+"|"+email+"|"+"\n")
                print("Record Updated !!")
                found=True
             else:
                f.write(i)
                
        if not found:
            print("Record not found, can not update !!")
            
def delete():
    with open(file,"r") as f:
     data=f.readlines()
    empid=input("Enter the employee ID to delete data :")
    found=False

    with open(file,"w") as f:
                
        for i in data:
         a=i.strip().split("|")
         if a[0]==empid:
            print("Record Deleted !!")
            found=True
         else:
            f.write(i)

    if not found:
        print("Record not found, can not delete !!")

def sort():
    with open(file,"r") as f:
        data=f.readlines()

    print("1. Sort by Employee ID ")
    print("2. Sort by Employee's Age ")
    print("3. Sort by Employee's date of joining ")

    choice=int(input("Enter ur choice : "))

    for i in range(len(data)):
      for j in range(i+1,len(data)):
          a=data[i].split("|")
          b=data[j].split("|")

          if choice==1:
              x=int(a[0])
              y=int(b[0])

          elif choice==2:
              x=int(a[2])
              y=int(b[2])

          elif choice==3:
              day,month,year=a[3].split("-")
              x=(int(year),int(month),int(day))

              day,month,year=b[3].split("-")
              y=(int(year),int(month),int(day))

          else:
              print("Invalid Choice !")
              return 
          if x > y:
           data[i],data[j]=data[j],data[i]
   
   
    with open(file,"w")as f:
        f.writelines(data)
    print("Record has been sorted successfully !")
    




ch=0
while(ch!=10):
    print("\n---Employee Management Record---\n")
    print("1.Insert\n2.Update\n3.Delete\n4.Search\n5.Display\n6.Sort\n10.Exit") 
    print("-------------\n") 
    ch=int(input("Enter your choice : "))

    if ch==1:
        insert()
    
    elif ch==2:
        update()

    elif ch==3:
        delete()

    elif ch==4:
        search()

    elif ch==5:
        display()

    elif ch==6:
        sort()

    elif ch==10:
        exit()    


   