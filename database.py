
import sqlite3
from contextlib import contextmanager


class CountryDatabaseManager:

    def __init__(self, db_name="countries.db"):
        self.db_name = db_name
        self.create_table()

    @contextmanager
    def get_connection(self):

        connection = sqlite3.connect(self.db_name)
        connection.row_factory = sqlite3.Row

        try:
            yield connection
            connection.commit()

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # CREATE TABLE
    def create_table(self):

        with self.get_connection() as conn:

            conn.execute("""
                CREATE TABLE IF NOT EXISTS countries (
                    name TEXT PRIMARY KEY,
                    capital TEXT NOT NULL,
                    population INTEGER NOT NULL,
                    area REAL NOT NULL
                )
            """)

        print("Database table created successfully!")

    # CREATE
    def insert_country(self, country):

        with self.get_connection() as conn:

            conn.execute("""
                INSERT INTO countries
                (name, capital, population, area)
                VALUES (?, ?, ?, ?)
            """, (
                country["name"],
                country["capital"],
                country["population"],
                country["area"]
            ))

    # READ ALL
    def get_all_countries(self):

        with self.get_connection() as conn:

            cursor = conn.execute(
                "SELECT * FROM countries ORDER BY rowid"
            )

            return [dict(row) for row in cursor.fetchall()]

    # READ ONE
    def get_country(self, country_name):

        with self.get_connection() as conn:

            cursor = conn.execute("""
                SELECT * FROM countries
                WHERE name = ?
            """, (country_name,))

            result = cursor.fetchone()

            return dict(result) if result else None

    # UPDATE
    def update_country(self, country_name, country):

        with self.get_connection() as conn:

            cursor = conn.execute("""
                UPDATE countries
                SET capital = ?,
                    population = ?,
                    area = ?
                WHERE name = ?
            """, (
                country["capital"],
                country["population"],
                country["area"],
                country_name
            ))

            return cursor.rowcount > 0

    # DELETE
    def delete_country(self, country_name):

        with self.get_connection() as conn:

            cursor = conn.execute("""
                DELETE FROM countries
                WHERE name = ?
            """, (country_name,))

            return cursor.rowcount > 0

    # INSERT OR UPDATE
    def upsert_country(self, country):

        with self.get_connection() as conn:

            conn.execute("""
                INSERT INTO countries
                (name, capital, population, area)

                VALUES (?, ?, ?, ?)

                ON CONFLICT(name) DO UPDATE SET
                    capital = excluded.capital,
                    population = excluded.population,
                    area = excluded.area
            """, (
                country["name"],
                country["capital"],
                country["population"],
                country["area"]
            ))


if __name__ == "__main__":

    db = CountryDatabaseManager()

    print("\nAll countries:")

    for country in db.get_all_countries():
        print(country)
