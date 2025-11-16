# Проинициализировать базу банных
from database.db import Base , Sessionlocal, engine
from models.orders import Order
from models.products import Product

def init_database():
    Base.metadata.drop_all(bind=engine)  #удалить все таблички из базы данных
    Base.metadata.create_all(bind=engine) #создать все таблички в базу данных

    #заполнение таблиц, тестовые данные
    session = Sessionlocal()

#добавление одной строки, это одной строчкой
    p1 = Product(name = "Молоко 1 л", price=85, count=15)
    session.add(p1)

#добавить список посностью
    lst = [
        Product(name = "Хлеб", price=25, count=5),
        Product(name = "Гречка", price=85, count=56),
        Product(name = "Сахар", price=60, count=50)
    ]
    session.add_all(lst)
    session.commit()#сохранить изменения

    lst2 = [
        Order(
        customer_name = "Петя", 
        phone_number="89997778888",
        product_id = 1,
        count=3
    ),
        Order(
        customer_name = "Вася", 
        phone_number="89997778899",
        product_id = 2,
        count=6
    ),

        Order(
        customer_name = "Костя", 
        phone_number="89937778888",
        product_id = 3,
        count=6
    ),

     Order(
        customer_name = "Жанна", 
        phone_number="896655536",
        product_id = 2,
        count=6
    ),

    ]
    session.add_all(lst2)
    session.commit()#сохранить изменения

    session.close()

if __name__ == "__main__":
    init_database()

