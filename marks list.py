try:
    mark=int(input("enter marks:"))
    if mark < 0 or mark>100:
        raise Exception("invalid marks range")
    if mark >=90:
        print("Grade:A")
    elif mark>=75:
        print("Grade:B")
    elif mark>=50:
        print("Grade:C")
    else:
        print("fail")
except ValueError:
    print("Invalid")
        