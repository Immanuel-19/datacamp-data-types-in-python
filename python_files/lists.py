# Create a list containing the names: baby_names
baby_names = ['Ximena', 'Aliza', 'Ayden', 'Calvin']

# Extend baby_names with 'Rowen' and 'Sandeep'
baby_names.extend(['Rowen', 'Sandeep'])

# Find the position of 'Rowen': position
position = baby_names.index('Rowen')

# Remove 'Rowen' from baby_names
baby_names.pop(position)

# Print baby_names
print(baby_names)


# looping over lists

with open('baby_names.csv') as file:
    names = [row.split(',')[3] for row in file]

unique_names = []

for i in range(len(names)):
    if names[i] in unique_names:
        continue
    else:
        unique_names.append(names[i])

print(len(unique_names))
print(len(names))

print(sorted(unique_names))
print(sorted(names))

