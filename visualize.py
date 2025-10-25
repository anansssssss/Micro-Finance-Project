import matplotlib.pyplot as plt
from simulation import Simulation

def visualize_results(df):
    """Plot simulation metrics from the results DataFrame."""
    plt.style.use("seaborn-v0_8-darkgrid")
    
    # 1️⃣ Default Rate & Average Reliability
    fig, ax1 = plt.subplots(figsize=(9, 5))
    ax1.plot(df["Month"], df["Default Rate"] * 100, marker='o', label="Default Rate (%)", color="crimson")
    ax1.set_ylabel("Default Rate (%)", color="crimson", fontsize=11)
    ax1.set_xlabel("Month")
    ax2 = ax1.twinx()
    ax2.plot(df["Month"], df["Average Reliability"], marker='o', label="Average Reliability", color="teal")
    ax2.set_ylabel("Average Reliability", color="teal", fontsize=11)
    plt.title("📉 Default Rate vs 📈 Average Reliability", fontsize=14, fontweight='bold')
    plt.show()

    # 2️⃣ Payments Overview
    plt.figure(figsize=(9, 5))
    plt.plot(df["Month"], df["Amount Paid This Month"], marker='o', label="Amount Paid This Month ($)")
    plt.plot(df["Month"], df["Cumulative Paid"], marker='s', label="Cumulative Paid ($)")
    plt.title("💵 Payments Over Time", fontsize=14, fontweight='bold')
    plt.xlabel("Month")
    plt.ylabel("USD")
    plt.legend()
    plt.show()

    # 3️⃣ Missed Payments & Defaults
    plt.figure(figsize=(9, 5))
    plt.bar(df["Month"], df["Total Missed Payments"], color="orange", alpha=0.7, label="Missed Payments")
    plt.plot(df["Month"], df["Total Defaults"], color="red", marker='o', label="Total Defaults")
    plt.title("⚠️ Missed Payments & Defaults Over Time", fontsize=14, fontweight='bold')
    plt.xlabel("Month")
    plt.ylabel("Count")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    print("✅ visualize.py is running...")
    
    # Run a quick simulation and visualize
    borrowers = Simulation.create_random_group(size=6)
    sim = Simulation(borrowers, months=12)
    df = sim.run()
    visualize_results(df)
