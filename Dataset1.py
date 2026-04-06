import numpy as np
import os

def extract_digits(id_number): #Extract unique digits from the group leader's ID. 
    return sorted(set(int(digit) for digit in str(id_number)))

def generate_random_number(digits):
    """ Generate a random number between 0 and 999 using specified digits. """
    return int(''.join(str(np.random.choice(digits)) for _ in range(np.random.randint(1, 4))))

def generate_datasets(seed, sizes, digits, folder='dataset1'):
    np.random.seed(seed)
    
    # Create the folder if it doesn't exist
    if not os.path.exists(folder):
        os.makedirs(folder)
    
    for size in sizes:
        # Generate random dataset with integers composed of the allowed digits
        data = [generate_random_number(digits) for _ in range(size)]
        
        # Save dataset to a text file in the specified folder
        filename = os.path.join(folder, f"dataset_{size}.txt")
        np.savetxt(filename, data, fmt='%d')
        print(f"Saved dataset of size {size} to {filename}")

group_leader_id = 1221305247 #Wong Tek Ken's ID
sizes = [100, 1000, 10000, 100000, 500000, 1000000]
allowed_digits = extract_digits(group_leader_id)

generate_datasets(group_leader_id, sizes, allowed_digits)
