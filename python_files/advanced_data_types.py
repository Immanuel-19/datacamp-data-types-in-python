# Counting made easy

from collections import Counter

fruits = ['Apple', 'Orange', 'Pineapple', 'Apple', 'Apple', 'Mango', 'Orange', 'Pineapple', 'Mango', 'Apple', 'Mango']

fruits_count = Counter(fruits)

print(fruits_count)
print(fruits_count['Apple'])

print(fruits_count.most_common(3))



# Dataclasses

from dataclasses import dataclass

@dataclass
class Cookie:
    name: str
    quantity: int = 0


chocolate_chip = Cookie('Chocolate Chip', 12)

print(chocolate_chip.name)
print(chocolate_chip.quantity)

chocolate_chip.quantity += 5

print(chocolate_chip.quantity)


# Converting dataclasses to a dictionary or tuple

from dataclasses import asdict, astuple

print(asdict(chocolate_chip))
print(astuple(chocolate_chip))


# Custom properties

from decimal import Decimal

@dataclass
class Cookie:
    name: str
    cost: Decimal
    quantity: int

    @property
    def value_of_goods(self):
        return int(self.quantity) * self.cost


peanut = Cookie('Peanut Butter', Decimal('1.2'), 8)

print(peanut.value_of_goods)