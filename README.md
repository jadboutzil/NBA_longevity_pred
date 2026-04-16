#  NBA Longevity API

This project provides a simple API to predict whether an NBA player is likely to have a career lasting **at least 5 years**, based on their performance statistics.

---

##  Setup (local environment)

### 1. Clone / download the project

Unzip the project folder and navigate into it:

```bash
cd Test_Data_Science_fait
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate environment
####  Windows

```bash
venv\Scripts\activate
```
#### Mac/Linux

```bash
source venv/bin/activate
```
### 4. Install dependencies

```bash
pip install -r requirements.txt
```
##  Run the API

```bash
python -m main
```
##  Use the API

Once the server is running, open:

http://127.0.0.1:8000/docs

This gives you an interactive interface to test the API.

##  Example request

You can try this example directly in /docs:

```json
{
  "GP": 74,
  "MIN": 27.5,
  "PTS": 11.8,
  "FGM": 4.7,
  "FGA": 10.3,
  "FG%": 45.6,
  "FTM": 1.8,
  "FTA": 2.2,
  "FT%": 82.0,
  "REB": 4.1,
  "AST": 3.2,
  "STL": 1.1,
  "BLK": 0.4,
  "TOV": 1.9,
  "3PA": 3.6,
  "3P%": 37.0
}
```
##  Run with Docker

Make sure Docker Desktop is running.

### Build the image

```bash
docker build -t nba-longevity-api .
```

### Run the container

```bash
docker run -p 8000:8000 nba-longevity-api
```

Then open:

http://127.0.0.1:8000/docs

## Run tests : 

```bash
pytest
```















