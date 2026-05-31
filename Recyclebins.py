# Recyclable items (Blue Bin)
recyclable = [
    # Paper
    "printed paper", "writing paper", "newspapers", "flyers", "brochures",
    "magazines", "books", "envelopes", "red packets", "namecards",
    "calendars", "greeting cards", "gift wrapping paper", "shredded paper",
    "receipts", "cardboard boxes", "paper packaging", "egg trays",
    "beverage cartons", "paper towel tubes", "toilet roll tubes",
    "tissue boxes", "paper bags",

    # Plastic
    "beverage bottles", "shampoo bottles", "soap bottles",
    "detergent bottles", "cds", "dvd cases", "plastic bags",
    "bubble wrap", "ziplock bags", "bread bags",

    # Glasso
    "glass bottles", "food jars", "cosmetic bottles",
    "medicine bottles", "drinking glasses",

    # Metal
    "beverage cans", "food tins", "biscuit tins",
    "bottle caps", "aerosol cans", "aluminium foil",
    "paint cans", "cutlery"
]

# Non-recyclable items (Blue Bin)
non_recyclable = [
    # Paper
    "diapers", "paper towels", "tissues", "toilet paper",
    "pizza boxes", "food contaminated paper", "wax paper",

    # Plastic
    "chip bags", "blister packs", "styrofoam",
    "expired credit cards", "toys", "drinking straws",

    # Glass
    "pyrex", "ceramics", "light bulbs",
    "mirrors", "windows",

    # Metal & Others
    "rusty cans", "dirty aluminium foil",
    "batteries", "power banks", "electronics",
    "clothes", "shoes", "food waste"
]
def check_item(item):
    item = item.lower().strip()

    if item.endswith("s"):
        item = item[:-1]

    for r in recyclable:
        if r in item or item in r:
            return "Recyclable (Blue Bin)"

    for n in non_recyclable:
        if n in item or item in n:
            return  "Non-recyclable (Do NOT put in Blue Bin)"

    return "Item not found"


user_item = input("Enter an item to check: ")
result = check_item(user_item)
print(result)
