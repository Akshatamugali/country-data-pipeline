
import requests
import pandas as pd
import matplotlib.pyplot as plt


API_URL = "http://127.0.0.1:8000/countries"


def fetch_countries():

    print("Connecting to FastAPI...")

    response = requests.get(
        API_URL,
        timeout=30
    )

    response.raise_for_status()

    countries = response.json()

    print("Data fetched successfully!")

    return countries


def create_dataframe(countries):

    df = pd.DataFrame(countries)

    print("\n========== COUNTRY DATA ==========\n")

    print(df.to_string(index=False))

    return df


def export_csv(df):

    df.to_csv(
        "exported_countries.csv",
        index=False
    )

    print("\nCSV file exported successfully!")


def create_scatter_plot(df):

    plt.figure(figsize=(12, 7))

    plt.scatter(
        df["population"],
        df["area"],
        color="royalblue",
        edgecolors="black",
        alpha=0.75,
        s=80
    )

    plt.title(
        "Population vs Area of First 20 Countries",
        fontsize=15
    )

    plt.xlabel(
        "Population",
        fontsize=12
    )

    plt.ylabel(
        "Area (sq. km)",
        fontsize=12
    )

    plt.grid(
        True,
        linestyle="--",
        alpha=0.5
    )

    plt.tight_layout()

    plt.savefig(
        "population_vs_area.png",
        dpi=300
    )

    print("\nScatter plot saved successfully!")

    plt.show()


if __name__ == "__main__":

    print("COUNTRY DATA CLIENT STARTED")

    countries = fetch_countries()

    if not countries:

        print("No country records found!")

    else:

        df = create_dataframe(countries)

        export_csv(df)

        create_scatter_plot(df)

    print("\nPROJECT COMPLETED SUCCESSFULLY!")
