names_and_ages = {'Mary': 20, 'Peter': 15, 'Ahmed': 21, 'Immanuel': 19}

if 'James' in names_and_ages:
    print('Name found!')
else:
    print('Name not found!')

names_and_ages.update([('Paul', 18)])

print(names_and_ages)