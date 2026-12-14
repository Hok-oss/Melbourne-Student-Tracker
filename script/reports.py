import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import csv
from datetime import datetime
from database import connect_db
from matplotlib.figure import figure
from matplotlib.backends.backend_tkagg import FigureCanvasTKAgg