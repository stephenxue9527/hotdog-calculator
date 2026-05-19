import math
HOT_DOGS_PER_PKG = 10
BUNS_PER_PKG = 8

num_people = int(input("Enter the number of people attending the cookout: "))
dogs_per_person = int(input("Enter the number of hot dogs each person will get: "))

total_needed = num_people * dogs_per_person
hot_dog_packages = math.ceil(total_needed / HOT_DOGS_PER_PKG)
bun_packages = math.ceil(total_needed / BUNS_PER_PKG)
leftover_hot_dogs = (hot_dog_packages * HOT_DOGS_PER_PKG) - total_needed
leftover_buns = (bun_packages * BUNS_PER_PKG) - total_needed

print("\n--- Cookout Supply Results ---")
print("Minimum packages of hot dogs required:", hot_dog_packages)
print("Minimum packages of hot dog buns required:", bun_packages)
print("Hot dogs left over:", leftover_hot_dogs)
print("Hot dog buns left over:", leftover_buns)
