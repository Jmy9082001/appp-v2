
# -*- coding: utf-8 -*-
import sqlite3
import pandas as pd
import streamlit as st
import datetime as dt

st.set_page_config(page_title="Mi Hogar en Orden (Mobile)", page_icon="🧺", layout="centered")

DB_PATH = "mi_hogar_en_orden.db"

def init_db():
    with sqlite3.connect(DB_PATH) as con:
        cur = con.cursor()
        cur.execute('CREATE TABLE IF NOT EXISTS inventory (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, category TEXT, quantity REAL, unit TEXT, location TEXT, date_added TEXT, expiry_date TEXT, low_stock_threshold REAL, avg_duration_days INTEGER, notes TEXT)')
        cur.execute('CREATE TABLE IF NOT EXISTS purchases (id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT, store TEXT, total REAL, notes TEXT, created_at TEXT)')
        cur.execute('CREATE TABLE IF NOT EXISTS purchase_items (id INTEGER PRIMARY KEY AUTOINCREMENT, purchase_id INTEGER, item_name TEXT, category TEXT, quantity REAL, unit TEXT, unit_price REAL, subtotal REAL, FOREIGN KEY(purchase_id) REFERENCES purchases(id) ON DELETE CASCADE)')
        cur.execute('CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)')
        cur.execute("INSERT OR IGNORE INTO settings(key,value) VALUES('alert_days','7')")
        cur.execute("INSERT OR IGNORE INTO settings(key,value) VALUES('monthly_budget','0')")
        con.commit()

def df_inventory():
    with sqlite3.connect(DB_PATH) as con:
        df = pd.read_sql_query("SELECT * FROM inventory", con)
    return df

MOBILE_WIDTH = 420

def product_card(row, alert_days):
    st.markdown(f"""
    <div style='max-width:{MOBILE_WIDTH}px;border:1px solid #eee;border-radius:12px;padding:10px;margin:6px 0'>
      <b>{row['name']}</b> - {row.get('quantity',0)} {row.get('unit','u')}
    </div>
    """, unsafe_allow_html=True)

init_db()

st.markdown(f"""<div style='max-width:{MOBILE_WIDTH}px;margin:0 auto;text-align:center'><h2>🧺 Mi Hogar en Orden</h2></div>""", unsafe_allow_html=True)

tab = st.radio("Navegación", ["Inicio","Inventario","Alertas"])

if tab == "Inicio":
    st.write("Bienvenido a la app prototipo móvil.")

elif tab == "Inventario":
    inv = df_inventory()
    if inv.empty:
        st.info("Inventario vacío.")
    else:
        for _, r in inv.iterrows():
            product_card(r, 7)

elif tab == "Alertas":
    st.warning("Aquí aparecerán las alertas inteligentes.")
