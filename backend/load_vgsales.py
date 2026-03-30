import pandas as pd
from sqlalchemy.orm import Session

from backend import crud, models
from backend.database import SessionLocal, engine


CSV_PATH = "csv/vgsales.csv"


def load_csv_to_db():
    # Drop and recreate schema to adapt siempre al ultimo modelo de SQLAlchemy
    models.Base.metadata.drop_all(bind=engine)
    models.Base.metadata.create_all(bind=engine)
    df = pd.read_csv(CSV_PATH)

    # Map supported column names (inglés/español) y descartar columnas de ventas
    column_aliases = {
        "name": ["name", "nombre"],
        "platform": ["platform", "plataforma"],
        "year": ["year", "año"],
        "genre": ["genre", "género"],
        "publisher": ["publisher", "editor", "compañía"]
    }

    selected_cols = {}
    lower_columns = {c.lower(): c for c in df.columns}

    for target, candidates in column_aliases.items():
        for candidate in candidates:
            if candidate.lower() in lower_columns:
                selected_cols[target] = lower_columns[candidate.lower()]
                break
        if target not in selected_cols:
            raise ValueError(f"Columna requerida no encontrada en CSV: {target} (buscando {candidates})")

    df = df[list(selected_cols.values())].copy()
    df = df.rename(columns={v: k for k, v in selected_cols.items()})

    print("Datos cargados desde CSV (5 primeras filas):")
    print(df.head())

    db: Session = SessionLocal()
    try:
        # Clears existing data para sobrescritura
        db.query(models.Game).delete()
        db.commit()

        for _, row in df.iterrows():
            db_game = models.Game(
                name=str(row["name"]).strip(),
                platform=str(row["platform"]).strip(),
                year=int(row["year"]) if not pd.isna(row["year"]) else None,
                genre=str(row["genre"]).strip() if not pd.isna(row["genre"]) else None,
                publisher=str(row["publisher"]).strip() if not pd.isna(row["publisher"]) else None,
            )
            db.add(db_game)

        db.commit()
        print(f"{len(df)} registros importados a la base de datos.")
    finally:
        db.close()


if __name__ == "__main__":
    load_csv_to_db()
