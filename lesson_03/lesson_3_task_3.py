from address import Address
from mailing import Mailing

mailing = Mailing(
    to_address=Address("190000", "Санкт-Петербург", "Почтамтская", "5", "12"),
    from_address=Address("101000", "Москва", "Мясницкая", "8", "4"),
    cost=350,
    track="RU123456789",
)

sender = mailing.from_address
recipient = mailing.to_address

print(
    f"Отправление {mailing.track} из {sender.postal_code}, {sender.city}, "
    f"{sender.street}, {sender.house} - {sender.apartment} "
    f"в {recipient.postal_code}, {recipient.city}, "
    f"{recipient.street}, {recipient.house} -{recipient.apartment}. "
    f"Стоимость {mailing.cost} рублей."
)
