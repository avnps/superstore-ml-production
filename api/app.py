from fastapi import FastAPI
import pickle
import time
import sqlite3

app = FastAPI()

model = pickle.load(open(r"C:\Users\Pavan sai\Downloads\superstore_ml_system\model\model.pkl", "rb"))

conn = sqlite3.connect("../superstore.db", check_same_thread=False)
cur = conn.cursor()

@app.post("/predict")
def predict(quantity: int, discount: float):
    start = time.perf_counter()

    prediction = model.predict([[quantity, discount]])[0]

    latency = (time.perf_counter() - start) * 1000

    cur.execute(
        "INSERT INTO latency_logs VALUES (?, ?, CURRENT_TIMESTAMP)",
        ("LinearRegression_Superstore", latency)
    )
    conn.commit()

    return {
        "predicted_sales": round(prediction, 2),
        "latency_ms": round(latency, 2)
    }

@app.get("/latency")
def latency():
    return cur.execute(
        "SELECT * FROM latency_logs ORDER BY timestamp DESC"
    ).fetchall()
