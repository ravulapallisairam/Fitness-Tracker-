# -*- coding: utf-8 -*-
"""
Created on Fri Jul 18 09:41:25 2025

@author: saira
"""

import sqlite3

conn = sqlite3.connect('fitness.db')
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS fitness_log (
    date TEXT,
    steps INTEGER,
    workout_time INTEGER,
    calories INTEGER
)
''')

conn.commit()
conn.close()