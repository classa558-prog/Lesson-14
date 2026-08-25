user_str = input("Enter a string: ")
counter = 0
for i in user_str:
    if i == "A":
        print("A has been found.")
        print("At index", counter-2)
        break
    counter +=1
else:
    print("A has not been found.")
    
  
        
    