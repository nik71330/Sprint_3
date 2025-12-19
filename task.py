import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}
#1. Напиши геттеры
    @property
    def name_items (self):
        return self.__name_items
    @property
    def number_items (self):
        return self.__number_items
#2. Добавь товар в чек    
    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError ('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        if name not in self.__item_price:
            raise NameError ('Позиция отсутствует в товарном справочнике')
        self.__name_items.append(name)
        self.__number_items += 1        
#3. Удали товар из чека
    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError ('Позиция отсутствует в чеке')
        self.__name_items.remove(name)
        self.__number_items -= 1

#4. Посчитай общую стоимость товаров 

    def check_amount(self):
        total = []  
        for item in self.__name_items:
            total.append(self.__item_price[item])  

        total_sum = sum(total)  
    
        # Применяем скидку 10%, если товаров больше 10
        if len(self.__name_items) > 10:
            total_sum *= 0.9  
    
        return total_sum
        
#5. Вычисли НДС для товаров со ставкой 20%  

    def twenty_percent_tax_calculation (self):
        twenty_percent_tax = []
        total = []

        for item in self.__name_items:
            if self.__tax_rate.get(item) == 20:
                twenty_percent_tax.append(item)  
                price = self.__item_price[item]  

                if len(self.__name_items) > 10:
                    price = price * 0.9

                total.append(price)  

  
        total_tax = sum(price * 0.2 for price in total)
        return total_tax
    
#6. Вычисли НДС для товаров со ставкой 10%
    def ten_percent_tax_calculation (self):
        ten_percent_tax = []
        total = []
        for item_2 in self.__name_items:
            if self.__tax_rate.get(item_2) == 10:
                ten_percent_tax.append(item_2)
                price = self.__item_price[item_2]

                if len(self.__name_items) > 10:
                    price = price * 0.9    
                total.append(price)

        total_tax = sum(price * 0.1 for price in total)
        return total_tax   

#7. Посчитай общую сумму налогов     

    def total_tax(self):
        tax_20 = self.twenty_percent_tax_calculation()
        tax_10 = self.ten_percent_tax_calculation()
        return tax_20 + tax_10
    
#8. Верни номер телефона покупателя
    @staticmethod
    def get_telephone_number(telephone_number):
        if type(telephone_number) != int:
            raise ValueError('Необходимо ввести цифры')
        if len(str(telephone_number)) != 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        return f'+7{telephone_number}'

