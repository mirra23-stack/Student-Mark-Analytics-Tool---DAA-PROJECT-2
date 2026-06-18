marks_dataset = [85, 42, 98, 76, 55, 89, 34, 67, 91, 12, 78, 60]

print("Original Dataset:", marks_dataset)  
print("-" * 30)

choice = input("ENTER A OR D: ").upper()

if choice == 'A':
    marks_dataset.sort()                   
    print("Result:", *marks_dataset)        

elif choice == 'D':
    marks_dataset.sort(reverse=True)      
    print("Result:", *marks_dataset)       

else:
    print("Invalid Choice! Please run the code again and enter 'A' or 'D'.")