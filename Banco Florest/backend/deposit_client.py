from create_db import *
from datetime import datetime
import sqlite3

new = datetime.now()

deposit = deposit(user_deposit=290, date_hours=new,  pix_user='j3hd6Xofp')
session.add(deposit)
session.commit()



# Exemplo de conexão com SQLite
conn = sqlite3.connect("Banco Florest/db/banco-dados-cliente.db")
cursor = conn.cursor()

cursor.execute("SELECT SUM(user_deposit) FROM deposits;")
resultado_soma = cursor.fetchone()

# O resultado é uma tupla, o valor está no primeiro elemento
valor_total = resultado_soma[0]
# Buscamos o id do usuario

am = session.query(balance).filter_by(email='JulieCrisJ@gmail.com').first()

am.total_balance = valor_total
session.add(am)
session.commit()