import pandas as pd

us_cookies = ['Chocolate Chip', 'Brownies', 'Peanut Butter', 'Oreos', 'Oatmeal Raisin']
in_cookies = ['Punjabi', 'Fruit Cake Rusk', 'Marble Cookies', 'Kaju Pista Cookies', 'Almond Cookies']

top_pairs = list(zip(us_cookies, in_cookies))

print(top_pairs)


# Unpacking tuples

us_top_1, in_top_1 = top_pairs[0]

print(us_top_1)
print(in_top_1)


# Enumerating positions

for idx, item in enumerate(top_pairs):
    us, india = item
    print(idx, us, india)



# Using and unpacking tuples

names = pd.read_csv('baby_names.csv')

girl_names = names[names['GENDER'] == 'FEMALE']['NAME'].unique()[0:25]
boy_names = names[names['GENDER'] == 'MALE']['NAME'].unique()[0:25]

pairs = zip(girl_names, boy_names)

for rank, pair in enumerate(pairs):
    girl_name, boy_name = pair

    print(f'Rank {rank+1}: {girl_name} and {boy_name}')
