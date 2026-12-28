"""
Dean Langley :(
"""

from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import csv
import math
import random
from datetime import date
from html import escape
from db import *

#flask setup
app = Flask(__name__)

app.secret_key= 'test'

#main function stuff
init_db()

@app.route("/", methods = ["GET", "POST"])
def index():
    if request.method == "POST":
      toggle = request.form.get("toggle", "")
      print(f"toggle{toggle}")
      activity = request.form.get("activity", "").strip()
      timeS = request.form.get("timeStart", "").strip()
      timeE = request.form.get("timeEnd", "").strip()
      if(get_day(getDay())):
        print("a")
        updateDay(getDay(),(activity + " " + timeS + "," + timeE + ","),toggle)
      else:
        print("b")
        add_day(getDay(),(activity + " " + timeS + "," + timeE + ","),toggle)
      goal = get_day(getDay())[2].split(",")
      # goal = get_day(getDay())[2]
      print(f"goal {goal}")
      work = get_day(getDay())[1].split(",")
      print(f"work{work}")
      return render_template('index.html',work=work,goal=goal)
    return render_template('index.html',work="",goal="")






# dayCursor.close()
# day_db.close()

if __name__ == "__main__":
  app.debug = True
  app.run()