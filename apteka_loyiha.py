import psycopg2
from prettytable import PrettyTable

conn = psycopg2.connect(
    dbname="n75",
    user="postgres",
    password="3698",
    host="localhost",  # 127.0.0.1
    port="5432"
)
cur = conn.cursor()


# s2 = '''
# CREATE TABLE dorilar (
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100) NOT NULL,
#     make VARCHAR(20),
#     count INT,
#     price DECIMAL(12, 2)
# );

# '''


def insert_func(table_name):
    cur.execute(f"select *from {table_name}")
    columns = [i[0] for i in cur.description]

    data = []
    s_ = len(columns) * '%s,'
    s = s_[:-1]
    for i in columns[1:]:
        field = input(f"{i} ni kiriting: ")
        data.append(field)
    columns = ','.join(columns[1:])
    data_ = [int(i) if i.isdigit() else i for i in data]

    insert_query = f"""insert into {table_name} ({columns}) values{tuple(data_)}"""
    cur.execute(insert_query)
    print('Dori qoshildi', insert_query)


# insert_func('student')


# def view_all(table_name):
#     table = PrettyTable()
#     cur.execute(f"select *from {table_name}")
#     columns = [i[0] for i in cur.description]
#     table.field_names = columns
#     table.add_rows(cur.fetchall())
#     print(table)


def search_func(table_name):
    name = input('Dori nomini kiriting: ')
    cur.execute(f"select *from {table_name} where name = '{name}'")
    if not None:
        table = PrettyTable()
        columns = [i[0] for i in cur.description]
        table.field_names = columns
        table.add_rows(cur.fetchall())
        print(table)
        print(cur.fetchall())
    else:
        print("Bizda bu maxsulot mavjud emas!")


search_func('dorilar')

# conn.commit()
# conn.close()

# s3='''
# INSERT INTO teacher (name, phone, email)
# VALUES
# ('Ali Karimov', '+998901234567', 'ali.karimov@example.com'),
# ('Dilnoza Rahimova', '+998933334455', 'dilnoza.rahimova@example.com'),
# ('Jasur Tursunov', '+998907778899', 'jasur.tursunov@example.com'),
# ('Malika Xudoyberdiyeva', '+998935551122', 'malika.xudoyberdiyeva@example.com');

# '''
# # Malumot qo‘shish

# cur.execute(sql1)
# s = cur.fetchall()
# print(s)
# for item in s:
#     print(item[0],item[1])

conn.commit()
conn.close()

#
# table_name = 'dorilar'
# name = 'sitramon'
# cur.execute(f"select *from {table_name} where name = '{name}'")
# print(cur.fetchall())

# qoshish ....
# update ....
# delete ...


# view
# detail
# card
