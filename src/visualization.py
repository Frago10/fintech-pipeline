import matplotlib.pyplot as plt
import seaborn as sns   

def plot_category_spending(df):
    # Gasto TOTAL por categoría (suma, no promedio)
    category_totals = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    plt.figure(figsize=(10, 6))
    category_totals.plot(kind="bar", color="steelblue")
    plt.title("Gasto Total por Categoría", fontsize=14, fontweight='bold')
    plt.xlabel("Categoría")
    plt.ylabel("Gasto Total ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_time_series(df):
    # Transacciones agrupadas por MES (evita amontonamiento)
    df["year_month"] = df["timestamp"].dt.to_period("M")
    monthly_transactions = df.groupby("year_month").size()
    
    plt.figure(figsize=(12, 6))
    monthly_transactions.plot(kind="line", marker="o", color="steelblue", linewidth=2)
    plt.title("Cantidad de Transacciones por Mes", fontsize=14, fontweight='bold')
    plt.xlabel("Mes")
    plt.ylabel("Número de Transacciones")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_fraud_distribution(df):
    # Fraude rate por categoría
    fraud_by_category = df.groupby("category")["is_fraud"].agg(["sum", "count"])
    fraud_by_category["fraud_rate"] = (fraud_by_category["sum"] / fraud_by_category["count"] * 100).round(2)
    fraud_by_category = fraud_by_category.sort_values("fraud_rate", ascending=False)
    
    plt.figure(figsize=(10, 6))
    fraud_by_category["fraud_rate"].plot(kind="bar", color="coral")
    plt.title("Fraude Rate (%) por Categoría", fontsize=14, fontweight='bold')
    plt.xlabel("Categoría")
    plt.ylabel("Porcentaje de Fraude (%)")
    plt.xticks(rotation=45)
    plt.axhline(y=df["is_fraud"].mean()*100, color="red", linestyle="--", label="Promedio General")
    plt.legend()
    plt.tight_layout()
    plt.show()