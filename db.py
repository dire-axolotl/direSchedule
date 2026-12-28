import sqlite3
import random
from datetime import date

#db setup
DAY_DB = "day.db"

def init_db():
  day_db = sqlite3.connect(DAY_DB)
  
  dayCursor = day_db.cursor()
  day_db.execute("CREATE TABLE IF NOT EXISTS Days (date TEXT, work TEXT)")

def add_day(date,work):
  day_db = sqlite3.connect(DAY_DB)
  dayCursor = day_db.cursor()
  dayCursor.execute("""INSERT INTO Days VALUES (?, ?)""", (date,work))
  day_db.commit()
  day_db.close()
  print(f"you {work}")
  

def get_day(day):
  day_db = sqlite3.connect(DAY_DB)
  dayCursor = day_db.cursor()
  # dayCursor.execute("SELECT work FROM Days WHERE date = ?", (day,))
  dayCursor.execute("SELECT date, work FROM Days")
  work = dayCursor.fetchall()
  print(f"final {work}")

  day_db.close()
  return work

def getDay():
  dateList  = date.today()
  day = dateList.strftime("%c").split(" ")
  print(dateList)
  return day[1]+" "+day[2]+" "+day[4]

init_db()
day = getDay()
print(f"a {day}")
add_day(day,"awsome")
output = get_day(day)
print(output)



