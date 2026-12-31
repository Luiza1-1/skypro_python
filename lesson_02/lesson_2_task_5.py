def month_to_season(month):
    if month in (12, 1, 2):
        return "Зима"
    if month in (3, 4, 5):
        return "Весна"
    if month in (6, 7, 8):
        return "Лето"
    if month in (9, 10, 11):
        return "Осень"
    raise ValueError("Номер месяца должен быть от 1 до 12")


if __name__ == "__main__":
    print(month_to_season(2))
