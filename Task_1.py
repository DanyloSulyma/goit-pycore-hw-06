from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    # Ім'я є обов'язковим полем
    pass

class Phone(Field):
    def __init__(self, value):
        # Валідація: номер має складатися рівно з 10 цифр
        if not (len(value) == 10 and value.isdigit()):
            raise ValueError("Номер телефону має містити 10 цифр.")
        super().__init__(value)

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number):
        self.phones.append(Phone(phone_number))

    def remove_phone(self, phone_number):
        # Шукаємо телефон у списку за значенням value
        phone_to_remove = self.find_phone(phone_number)
        if phone_to_remove:
            self.phones.remove(phone_to_remove)

    def edit_phone(self, old_number, new_number):
        # Перевіряємо новий номер перед редагуванням
        new_phone = Phone(new_number) 
        for i, phone in enumerate(self.phones):
            if phone.value == old_number:
                self.phones[i] = new_phone
                return
        raise ValueError(f"Номер {old_number} не знайдено.")

    def find_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, record):
        # Використовуємо ім'я як ключ для словника self.data
        self.data[record.name.value] = record

    def find(self, name):
        # Повертає запис або None, якщо не знайдено
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]
