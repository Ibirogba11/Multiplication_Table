def Table ():
    while True:
        num = int(input("Input a number, to get the multiplication of the number"))
        
        
    
        for i in range(1,13):
            result = i * num
            print(f" The result of {i} * {num} = {result}")
    
        again = input("Do you want to try another one, yes/no").lower()
        if again == 'yes':
            continue
        elif again == 'no':
            break
        else:
            print("Wrong Input!")
            break
        
    
    
        
    
Table()             