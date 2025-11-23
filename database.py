import sqlite3
import os
from models import Seal

DB_NAME = "seals.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS seals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            seal_type TEXT,
            location TEXT,
            diet TEXT,
            description TEXT,
            fun_facts TEXT,
            image_url TEXT,
            distribution_map_url TEXT
        )
    """)
    
    # Check if empty and seed some data
    cursor.execute("SELECT count(*) FROM seals")
    count = cursor.fetchone()[0]
    if count == 0:
        seed_data(cursor)
    
    conn.commit()
    conn.close()

def seed_data(cursor):
    seals = [
        ("Foca Común", "Phoca vitulina", "Hemisferio Norte", "Peces, calamares", "La foca más extendida del mundo.", "Pueden dormir bajo el agua.", "https://upload.wikimedia.org/wikipedia/commons/thumb/2/25/Phoca_vitulina_at_the_Zoologischer_Garten_Berlin.JPG/640px-Phoca_vitulina_at_the_Zoologischer_Garten_Berlin.JPG", "https://upload.wikimedia.org/wikipedia/commons/thumb/9/97/Phoca_vitulina_range_map.svg/640px-Phoca_vitulina_range_map.svg.png"),
        ("Foca Leopardo", "Hydrurga leptonyx", "Antártida", "Pingüinos, otras focas, krill", "Gran depredador del océano Antártico.", "Es la segunda especie de foca más grande.", "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c2/Leopard_Seal_2.jpg/640px-Leopard_Seal_2.jpg", "https://upload.wikimedia.org/wikipedia/commons/thumb/5/51/Hydrurga_leptonyx_range_map.svg/640px-Hydrurga_leptonyx_range_map.svg.png"),
        ("Elefante Marino del Sur", "Mirounga leonina", "Océanos del sur", "Peces, calamares", "La foca más grande del mundo.", "Los machos tienen una nariz en forma de trompa.", "https://upload.wikimedia.org/wikipedia/commons/thumb/4/41/Elephant_seals_on_Piedras_Blancas_beach_4.jpg/640px-Elephant_seals_on_Piedras_Blancas_beach_4.jpg", "https://upload.wikimedia.org/wikipedia/commons/thumb/2/21/Mirounga_leonina_range_map.svg/640px-Mirounga_leonina_range_map.svg.png"),
        ("Foca de Weddell", "Leptonychotes weddellii", "Antártida", "Peces, bacalao antártico", "Conocida por sus inmersiones profundas.", "Pueden permanecer sumergidas hasta 80 minutos.", "https://upload.wikimedia.org/wikipedia/commons/thumb/0/08/Weddell_seal.jpg/640px-Weddell_seal.jpg", "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5e/Leptonychotes_weddellii_range_map.svg/640px-Leptonychotes_weddellii_range_map.svg.png")
    ]
    cursor.executemany("""
        INSERT INTO seals (name, seal_type, location, diet, description, fun_facts, image_url, distribution_map_url)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, seals)

def add_seal(seal: Seal):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO seals (name, seal_type, location, diet, description, fun_facts, image_url, distribution_map_url)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (seal.name, seal.seal_type, seal.location, seal.diet, seal.description, seal.fun_facts, seal.image_url, seal.distribution_map_url))
    conn.commit()
    conn.close()

def get_seals(query=None):
    conn = get_db_connection()
    cursor = conn.cursor()
    if query:
        search_term = f"%{query}%"
        cursor.execute("""
            SELECT * FROM seals 
            WHERE name LIKE ? OR seal_type LIKE ?
        """, (search_term, search_term))
    else:
        cursor.execute("SELECT * FROM seals")
    
    rows = cursor.fetchall()
    conn.close()
    
    return [Seal(
        id=row["id"],
        name=row["name"],
        seal_type=row["seal_type"],
        location=row["location"],
        diet=row["diet"],
        description=row["description"],
        fun_facts=row["fun_facts"],
        image_url=row["image_url"],
        distribution_map_url=row["distribution_map_url"]
    ) for row in rows]

def get_seal_by_id(seal_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM seals WHERE id = ?", (seal_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return Seal(
            id=row["id"],
            name=row["name"],
            seal_type=row["seal_type"],
            location=row["location"],
            diet=row["diet"],
            description=row["description"],
            fun_facts=row["fun_facts"],
            image_url=row["image_url"],
            distribution_map_url=row["distribution_map_url"]
        )
    return None
