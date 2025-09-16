# Connecting to document 'create_db.py'.
from create_db import *

# CRUD

# C- Create.

# Creat user.
new_user = User(name='Julie Cristian Joseph', email='JulieCrisJ@gmail.com', password='jcJp3xE', pix='j3hd6Xofp')
# Create a session the for user.
session.add(new_user)
# New we commit to the Database
session.commit()

amount_new = balance(total_balance=0, balance_update=0, email='JulieCrisJ@gmail.com' )
session.add(amount_new)
session.commit()