def basic_stats(df):
    return df.describe()

def transactions_by_category(df):
    return df.groupby("category")["amount"].sum().sort_values(ascending=False)

def fraud_rate(df):
    return df["is_fraud"].mean()

def top_users(df):
    return df.groupby("user_id")["amount"].sum().sort_values(ascending=False).head(10)