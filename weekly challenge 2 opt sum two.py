import numpy as np

# Weekly challenge 2: Sum two number optimized.
# Author: Ing. Arturo Javier Borbon Rojas.

# 1 Generate pseudo random values:
#n= 10 # number of elements
n=np.random.randint(0,100)
objective_value= np.random.randint(0,100)
value1= np.random.randint(0,100,n)

# 2 Print our pseudo random values
print("------------------")
print(" Our pseudo random values")
print("Our objective value is: ", objective_value)
print(f"The pseudo random list is:{value1} with n={n} objets")
print("------------------")

# 3 Define function
def two_sum_optimal(nums, target):
    seen={}
    counter=0

    for i, num in enumerate(nums):
        counter+=1
        complement= target-num

        # If complement is already on the dict, we won!
        if complement in seen:
            return f"""We found it! Index [{seen[complement]},{i}]"  
            in {counter} attemps."""
        
        seen[num]= i
    return "There is not solution""\n-----------"

# 4 Execute function
print(two_sum_optimal(value1, objective_value))