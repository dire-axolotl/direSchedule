import sqlite3
import random
from datetime import date

#log is true
#goal is false
#db setup
DAY_DB = "day.db"

def init_db():
  day_db = sqlite3.connect(DAY_DB)
  
  dayCursor = day_db.cursor()
  day_db.execute("CREATE TABLE IF NOT EXISTS Days (date TEXT UNIQUE, work TEXT, goal TEXT)")

def add_day(day,work,goal):
  day_db = sqlite3.connect(DAY_DB)
  dayCursor = day_db.cursor()
  dayCursor.execute("""INSERT INTO Days VALUES (?, ?, ?)""", (day,work,goal,))
  day_db.commit()
  day_db.close()
  # print(f"you {work}")
  

def get_day(day):
  day_db = sqlite3.connect(DAY_DB)
  dayCursor = day_db.cursor()
  # dayCursor.execute("SELECT work FROM Days WHERE date = ?", (day,))
  dayCursor.execute("SELECT date, work, goal FROM Days")
  work = dayCursor.fetchone()
  # print(f"final {work}")

  day_db.close()
  return work

def getDay():
  dateList  = date.today()
  day = dateList.strftime("%c").split(" ")
  print(dateList)
  return day[1]+" "+day[2]+" "+day[4]

#if log is true 
def updateDay(day,work,toggle):
  day_db = sqlite3.connect(DAY_DB)
  dayCursor = day_db.cursor()
  prevData = -1
  if(toggle):
    prevData = get_day(day)[2]
  else:
    prevData = get_day(day)[1]
  print(f"wow {prevData}")
  # work = get_day(day) + work
  if(toggle):
    dayCursor.execute("UPDATE Days SET goal =? WHERE date = ?",(prevData + work,day))
  else:
    dayCursor.execute("UPDATE Days SET work =? WHERE date = ?",(prevData + work,day))
  day_db.commit()


#testing
# init_db()
# day = getDay()
# print(f"a {day}")

# # add_day(day,"awsome")
# output = get_day(day)
# print(output)
# updateDay(day,"2")
# output = get_day(getDay())
# print(output)




