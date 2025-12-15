import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    def add_item_to_cheque(self, name):
        try:
            if len(name) == 0 or len(name) > 40:
                raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
            if name not in self.__item_price:
                raise NameError('Позиция отсутствует в товарном справочнике')
            else:
                self.__name_items.append(name)
                self.__number_items += 1

        except ValueError as e:
            print(e)
        except NameError as ne:
            print(ne)

    def delete_item_from_check(self, name):
        try:
            if name not in self.__name_items:
                raise NameError('Позиция отсутствует в чеке')
            else:
                self.__name_items.remove(name)
                self.__number_items -= 1

        except NameError as e:
            print(e)

    def check_amount(self):
        total = []

        for item in self.__name_items:
            price = self.__item_price.get(item, 0)
            total.append(price)

        if len(self.__name_items) > 10:
            discount = [price * 0.9 for price in total]
        else:
            discount = total

        return sum(discount)

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []

        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)
                total.append(self.__item_price[item])

        if len(self.__name_items) > 10:
            total = [price * 0.9 for price in total]

        tax_sum = sum([price * 0.2 for price in total])

        return tax_sum

    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []

        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)
                total.append(self.__item_price[item])

        if len(self.__name_items) > 10:
            total = [price * 0.9 for price in total]

        tax_sum = sum([price * 0.1 for price in total])

        return tax_sum

    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()

    @staticmethod
    def get_telephone_number(telephone_number):
        try:
            if isinstance(telephone_number, int):
                raise ValueError('Необходимо ввести цифры')

            phone_str = str(telephone_number)

            if len(phone_str) != 10:
                raise ValueError('Необходимо ввести 10 цифр после "+7"')

            return f"+7{telephone_number}"

        except ValueError as e:
            print(e)
            return type(e).__name__


register = OnlineSalesRegisterCollector()
register.add_item_to_cheque('молоко')
register.add_item_to_cheque('чипсы')
register.add_item_to_cheque('кола')
register.add_item_to_cheque('печенье')
print(register.check_amount())
register.delete_item_from_check('молоко')
print(register.twenty_percent_tax_calculation())
print(register.ten_percent_tax_calculation())
print(register.total_tax())
print(register.name_items)
print(register.get_telephone_number('123456789'))