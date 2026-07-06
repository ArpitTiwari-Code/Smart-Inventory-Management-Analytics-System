from inventory import *

print(add_product(
    "Boat Headphones",
    "Electronics",
    1999,
    25,
    1
))

print(view_products())

print(search_product("Boat"))

print(update_product(
    1,
    69999,
    15
))

print(delete_product(100))
