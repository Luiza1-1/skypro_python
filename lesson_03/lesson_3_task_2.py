from smartphone import Smartphone

catalog = [
    Smartphone("Samsung", "Galaxy A54", "+79000000001"),
    Smartphone("Apple", "iPhone 13", "+79000000002"),
    Smartphone("Xiaomi", "Redmi Note 12", "+79000000003"),
    Smartphone("Google", "Pixel 7", "+79000000004"),
    Smartphone("Honor", "90", "+79000000005"),
]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.phone_number}")
