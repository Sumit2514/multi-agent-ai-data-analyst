
import os
import numpy as np
import pandas as pd

def generate_customers(number_of_customers=300):

    np.random.seed(42)

    data = []

    for i in range(number_of_customers):

        tenure = np.random.randint(1, 73)
        monthly_charges = np.random.randint(300, 2500)

        complaints = np.random.randint(0, 6)
        usage_drop = np.random.randint(0, 90)
        late_payments = np.random.randint(0, 5)
        satisfaction = np.random.randint(1, 11)

        contract = np.random.choice(
            ["Monthly", "One Year", "Two Years"],
            p=[0.55, 0.30, 0.15]
        )

        internet = np.random.choice(
            ["Fiber", "DSL", "None"]
        )

        tech_support = np.random.choice(
            ["Yes", "No"]
        )

        total_charges = tenure * monthly_charges

        data.append({
            "customer_id": f"CUST{i+1:04d}",
            "tenure_months": tenure,
            "monthly_charges": monthly_charges,
            "total_charges": total_charges,
            "contract_type": contract,
            "internet_service": internet,
            "tech_support": tech_support,
            "complaints_last_90d": complaints,
            "usage_drop_pct": usage_drop,
            "late_payments_last_6m": late_payments,
            "satisfaction_score": satisfaction
        })

    df = pd.DataFrame(data)

    os.makedirs("data", exist_ok=True)

    df.to_csv(
        "data/customers.csv",
        index=False
    )

    print("Customer dataset generated successfully!")
    print("Total customers:", len(df))
    print("Columns:", list(df.columns))


if __name__ == "__main__":
    generate_customers()
