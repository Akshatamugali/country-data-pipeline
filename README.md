# 🌍 End-to-End Country Data Pipeline & Analytics System

## 📌 Project Overview

This project is an end-to-end data processing and analytics system developed using Python.

The project scrapes country information from Scrapethissite, stores the extracted data in an SQLite database using Object-Oriented Programming (OOP), exposes the data through a FastAPI REST API, and consumes it using a standalone client application.

The client uses Pandas for data processing, exports the data into a CSV file, and generates a scatter plot using Matplotlib.

- **Project Scope:** First 20 countries from the target website.

---

## 🎯 Project Objectives

- Scrape the first 20 countries from a website.
- Extract country name, capital, population, and area.
- Store country records in an SQLite database.
- Use Country Name as the natural primary key.
- Implement CRUD operations using an OOP-based database manager.
- Develop REST API endpoints using FastAPI.
- Fetch data using a standalone Python client.
- Convert API responses into a Pandas DataFrame.
- Export country data into CSV format.
- Generate a population versus area scatter plot.

---

## 🛠️ Technologies Used

| Technology | Purpose |
| :--- | :--- |
| **Python** | Main programming language |
| **Requests** | HTTP requests and API communication |
| **BeautifulSoup** | Web scraping |
| **SQLite** | Database management |
| **OOP** | Database architecture |
| **FastAPI** | REST API development |
| **Uvicorn** | API server |
| **Pandas** | Data processing |
| **Matplotlib** | Data visualization |

---

## 📂 Project Structure

```text
country_data_pipeline/
│
├── venv/
│
├── scraper.py
├── database.py
├── main.py
├── client.py
│
├── countries.db
├── exported_countries.csv
├── population_vs_area.png
│
└── README.md
```

---

## 🌐 Data Source

- **Website:** https://www.scrapethissite.com/pages/simple/

The project extracts the first 20 country records.

### Data Fields

| Field | Description | Data Type |
| :--- | :--- | :--- |
| `name` | Country name | String |
| `capital` | Capital city | String |
| `population` | Country population | Integer |
| `area` | Country area in square kilometres | Float |

---

## ⚙️ Installation and Setup

### Step 1: Clone or download the project

Download the repository from GitHub and open the project folder in VS Code.

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install required libraries

```bash
pip install requests beautifulsoup4 pandas matplotlib fastapi uvicorn
```

---

## 🚀 Project Execution

### Phase 1: Web Scraping

Execute:

```bash
python scraper.py
```

This script:

- Connects to the target website.
- Extracts the first 20 country records.
- Converts population into integer values.
- Converts area into floating-point values.
- Saves country records into SQLite.

### Phase 2: Database Management

Execute:

```bash
python database.py
```

The database manager implements the following CRUD operations:

| Operation | Method |
| :--- | :--- |
| **Create** | `insert_country()` |
| **Read All** | `get_all_countries()` |
| **Read One** | `get_country()` |
| **Update** | `update_country()` |
| **Delete** | `delete_country()` |

- **Database file:** `countries.db`
- **Table name:** `countries`
- **Primary key:** `name`

### Phase 3: FastAPI REST API

Start the API server:

```bash
python -m uvicorn main:app --reload
```

- **API base URL:** http://127.0.0.1:8000/
- **Swagger documentation:** http://127.0.0.1:8000/docs

#### REST API Endpoints

| HTTP Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/countries` | Retrieve all countries |
| `GET` | `/countries/{country_name}` | Retrieve a country by name |
| `POST` | `/countries` | Create a country |
| `PUT` | `/countries/{country_name}` | Update a country |
| `DELETE` | `/countries/{country_name}` | Delete a country |

### Phase 4: Client Application

Keep the FastAPI server running.

Open another terminal and execute:

```bash
python client.py
```

The client:

- Sends GET requests to the FastAPI endpoint.
- Retrieves country records.
- Converts JSON data into a Pandas DataFrame.
- Displays the DataFrame in the console.
- Exports data to a CSV file.

- **Generated file:** `exported_countries.csv`

### Phase 5: Data Visualization

The client application generates a scatter plot using Matplotlib.

- **Visualization Details:**
  - **X-axis:** Population
  - **Y-axis:** Area (sq. km)
  - **Title:** Population vs Area of First 20 Countries
  - **Gridlines:** Enabled

- **Generated file:** `population_vs_area.png`

---

## 📊 Expected Project Outputs

- `countries.db` – SQLite database containing country records.
- `exported_countries.csv` – Exported country dataset.
- `population_vs_area.png` – Scatter plot visualization.

---

## 🔄 Data Pipeline Architecture

```text
Target Website
      |
      v
BeautifulSoup Web Scraper
      |
      v
SQLite Database
      |
      v
FastAPI REST API
      |
      v
Python Client (Requests)
      |
      v
Pandas DataFrame
      |
      +------------------+
      |                  |
      v                  v
  CSV Export       Matplotlib
      |                  |
      v                  v
exported_          Scatter Plot
countries.csv      PNG Output
```

---

## 🧪 Testing

The following components are tested:

- Web scraping functionality.
- Database table creation.
- CRUD operations.
- API endpoint functionality.
- JSON response validation.
- Pandas DataFrame creation.
- CSV export.
- Scatter plot generation.

API endpoints can be tested using the interactive Swagger UI.

---

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Web scraping using BeautifulSoup.
- Working with HTTP requests.
- SQLite database operations.
- Object-Oriented Programming.
- REST API development using FastAPI.
- Data processing using Pandas.
- Data visualization using Matplotlib.
- Building an end-to-end Python data pipeline.

---

## 👨‍💻 Author

Your Name

---

## 📜 License

This project is developed for educational and academic purposes.