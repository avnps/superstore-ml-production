import pandas as pd
import pickle
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Load Excel
df = pd.read_csv(
    r"C:\Users\Pavan sai\Downloads\superstore_ml_system\data\superstore.csv",
    encoding="ISO-8859-1"
)


# Select features
df = df[["Quantity", "Discount", "Sales"]].dropna()

X = df[["Quantity", "Discount"]]
y = df["Sales"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print(" Superstore sales model trained")
