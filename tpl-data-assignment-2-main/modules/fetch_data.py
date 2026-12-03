import re
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from db.models import Cars
from config import DATABASE_URL

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def parse_hp(value):
    if pd.isna(value):
        return 0
    # Etsii ensimmäisen kokonaisluvun merkkijonosta (esim. "963 hp" -> 963, "70-85 hp" -> 70)
    match = re.search(r"\d+", str(value))
    return int(match.group()) if match else 0

def fetch_data():
    df = pd.read_csv("db/Cars Datasets 2025.csv", encoding="latin1")

    session = SessionLocal()
    for _, row in df.iterrows():
        car = Cars(
            make=str(row["Company Names"]).strip(),
            model=str(row["Cars Names"]).strip(),
            year=2025,  # CSV:ssä ei ole vuosisaraketta; asetetaan oletukseksi 2025
            engine_type=str(row["Engines"]).strip(),
            hp=parse_hp(row["HorsePower"]),
            fuel_type=str(row["Fuel Types"]).strip()
        )
        session.add(car)

    session.commit()
    session.close()
    print(f"Stored {len(df)} cars in the database.")

if __name__ == "__main__":
    fetch_data()