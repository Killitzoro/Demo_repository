import pandas as pd
import numpy as np
from datetime import datetime
import re


df1 = pd.read_excel(r"C:\Users\TS872LJ\OneDrive - EY\Security_diag\USR02.XLSX",dtype=str)
dialog_utyp = ['A','S']
df1_x = df1[df1['USTYP'].isin(dialog_utyp)]
unique_users = df1["BNAME"].dropna().unique()

