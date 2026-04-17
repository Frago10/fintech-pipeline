from src.generate_data import generate_transaction, data
from src.transform import load_data, clean_data, feature_engineering, save_data
from src.analysis import basic_stats, transactions_by_category, fraud_rate, top_users
from src.visualization import plot_category_spending, plot_time_series, plot_fraud_distribution

# 1. Generar datos
print("Generando dataset...")
# se ejecuta automáticamente al importar

# 2. Cargar
df = load_data("data/raw/transactions.json")

# 3. Limpiar
df = clean_data(df)

# 4. Feature engineering
df = feature_engineering(df)

# 5. Guardar
save_data(df, "data/processed/clean_data.csv")

# 6. Análisis
print(basic_stats(df))
print(transactions_by_category(df))
print("Fraud rate:", fraud_rate(df))
print(top_users(df))

# 7. Visualización
plot_category_spending(df)
plot_time_series(df)
plot_fraud_distribution(df)


