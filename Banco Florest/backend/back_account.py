from create_db import *
import create_db
from datetime import datetime


# Buscamos o id do usuario
amount_client = session.query(balance).filter_by(email='JulieCrisJ@gmail.com').first()

print(f'Savings\nR${amount_client.total_balance}')