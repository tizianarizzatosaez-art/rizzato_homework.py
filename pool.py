#      program: assignment.py
#         date: 1/15/2026
#       author: Tiziana Rizzato 
#  description: I created a program that assigns different values using the Input, processing, output process 

# input
length = int (input("Enter the lengh of the pool: "))
width = int(input("Enter the width of the pool: "))
depth = int (input ( " Enter depth of the pool: " ))

# processing

volume = length * width * depth

gallons =  volume / 7.5

trips = volume / 4000

# output
print(f"The total water needed to fill the pool is {gallons:.2f} gallons") 

# Check if steps are over or under 10,000
if trips > 1:
    print(f"You took {steps_number - 10000} steps over the recommended 10,000 steps.")
elif steps_number < 10000:
