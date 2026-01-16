import sqlite3

conn = sqlite3.connect('football.db')

cursor = conn.cursor()

query = """
insert into football (city, name) 
values ('Buffalo', 'Bills'),
        ('Denver', 'Broncos'),
        ('San Francisco', '49ers'),
            ('Seattle', 'Seahawks'),
            ('New England', 'Patriots'),
            ('Houston', 'Texans'),
            ('Los Angeles', 'Rams'),
            ('Chicago', 'Bears');
            
"""

cursor.execute(query)
conn.commit()
conn.close()