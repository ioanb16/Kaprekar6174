def kaprekar_routine(num_str):
    """
    Performs Kaprekar's routine on a 4-digit number string.
    """
    
    
    current_num = int(num_str)
    steps = 0
    
    print(f"--- Starting with {current_num} ---")

    
    while current_num != 6174 and current_num != 0:
        steps += 1
        
        
        num_str = str(current_num).zfill(4)
        
        
        if len(set(num_str)) == 1:
            print(f"Step {steps}: {num_str} -> All digits are the same. Routine stops.")
            break

        
        highest_str = "".join(sorted(num_str, reverse=True))
        
        
        lowest_str = "".join(sorted(num_str))
        
        
        highest = int(highest_str)
        lowest = int(lowest_str)
        current_num = highest - lowest
        
        
        print(f"Step {steps}: {highest} - {lowest} = {current_num}")

    print(f"\nFinished in {steps} steps.")


try:
    user_input = input("Enter a 4-digit number: ")
    
    
    if len(user_input) != 4 or not user_input.isdigit():
        print("Error: Please enter exactly 4 digits.")
    
    
    elif len(set(user_input)) == 1:
        print("Error: Please enter a number with at least two different digits.")
        

    else:
        kaprekar_routine(user_input)

except ValueError:
    print("Invalid input. Please enter a number.")