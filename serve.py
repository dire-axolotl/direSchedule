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

#flask setup
app = Flask(__name__)

app.secret_key= 'test'








# dayCursor.close()
# day_db.close()
