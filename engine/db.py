import csv
import sqlite3

con = sqlite3.connect("jarvis.db")
cursor = con.cursor()

#query = "CREATE TABLE IF NOT EXISTS sys_command(id integer primary key, name VARCHAR(100), path VARCHAR(1000))"
#cursor.execute(query)


# Adding personal info table
#query = "CREATE TABLE IF NOT EXISTS info(name VARCHAR(100), designation VARCHAR(50),mobileno VARCHAR(40), 
# email VARCHAR(200), city VARCHAR(300))"
#cursor.execute(query)

#query = """INSERT INTO info (name, designation, mobileno, email,city) VALUES (?, ?, ?, ?, ?)"""
#data = ("Gaupak Bahirudgi", "B Tech Engineering", "7796854203", "gauspakbahirudgi@gmail.com", "Solapur")
#cursor.execute(query, data)
#con.commit()