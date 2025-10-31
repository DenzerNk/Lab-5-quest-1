phone_book = {
    "Prikhodko":"+380971112233","Kropyvnytskyi":"+380662223344","Romanenko":"+380933334455","Derizemlya":"+380504445566","Zhuk":"+380675556677","Kuryanov":"+380996667788",
    "Dubovets":"+380637778899","Stroganov":"+380958889900","Nikolaenko":"+380689990011","Dron":"+380960001122"
}
def display_all(book: dict):
    print("\nТелефонний записник")
    if not book:
        print("Записник порожній")
    else:
        for name, phone in book.items():
            print(f"  {name}: {phone}")
def add_entry(book: dict):
    print("\nДодавання нового контакту")
    name = input("Введіть прізвище:").strip().capitalize()
    if not name:
        print("Прізвище не може бути порожнім")
        return
    if name in book:
        print(f"Контакт з прізвищем'{name}' вже існує")
        return
    phone = input("Введіть номер телефону форматом +380:").strip()
    if len(phone) != 10 or not phone[1:].isdigit():
        print("Неправильний номеру Номер має починатись з +380")
        return
    book[name] = phone
    print(f"Контакт '{name}' успішно додано")
def remove_entry(book: dict):
    print("\n--- Видалення контакту ---")
    name = input("Введіть прізвище контакту для видалення: ").strip().capitalize()
    try:
        del book[name]
        print(f"Контакт'{name}'успішно видалено")
    except KeyError:
        print(f"Контакт з прізвищем'{name}'не знайдено")
def display_sorted(book: dict):
    print("\nКонтакти (відсортовані за прізвищем)")
    if not book:
        print("Записник порожній")
    else:
        for name in sorted(book.keys()):
            print(f"  {name}: {book[name]}")
def find_phone_by_name(book: dict):
    print("\nПошук телефону за прізвищем")
    name = input("Введіть прізвище для пошуку:").strip().capitalize()
    phone = book.get(name)
    if phone:
        print(f"Номер телефону для '{name}': {phone}")
    else:
        print(f"Контакт з прізвищем '{name}' не знайдено")
def find_name_by_phone(book: dict):
    print("\nПошук прізвища за телефоном")
    phone_to_find = input("Введіть номер телефону для пошуку:").strip()
    found_name = None
    for name, phone in book.items():
        if phone == phone_to_find:
            found_name = name
            break
    if found_name:
        print(f"Цей номер належить контакту:'{found_name}'")
    else:
        print(f"Контакт з номером'{phone_to_find}'не знайдено")
def main_dialog():
    while True:
        print("1 Показати всі контакти")
        print("2 Додати новий контакт")
        print("3 Видалити контакт")
        print("4 Показати контакти відсортовані за прізвищем")
        print("5 Знайти телефон за прізвищем")
        print("6 Знайти прізвище за телефоном")
        print("0 Вийти з програми")
        choice = input("Введіть номер опції: ")
        if choice == '1':
            display_all(phone_book)
        elif choice == '2':
            add_entry(phone_book)
        elif choice == '3':
            remove_entry(phone_book)
        elif choice == '4':
            display_sorted(phone_book)
        elif choice == '5':
            find_phone_by_name(phone_book)
        elif choice == '6':
            find_name_by_phone(phone_book)
        elif choice == '0':
            print("\nПрограма завершена")
            break
        else:
            print("введено неправильну опцію")
if __name__ == "__main__":
    main_dialog()