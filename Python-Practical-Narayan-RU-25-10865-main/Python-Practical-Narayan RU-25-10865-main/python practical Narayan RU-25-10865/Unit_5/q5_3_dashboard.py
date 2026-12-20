# Name: Piyush Kumar | Roll No: RU-25-10964 | Unit: 5 | Question: 5.3
import numpy as np
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = [50, 55, 60, 58, 65, 70, 75, 72, 80, 85, 90, 95]
expenses = [35, 38, 40, 42, 43, 45, 48, 47, 50, 52, 55, 58]
ad_spend = [5, 6, 7, 6, 8, 9, 10, 9, 11, 12, 13, 14]
profit = [r - e for r, e in zip(revenue, expenses)]
cats = ["Tech", "Home", "Fashion", "Books"]
cat_sales = [320, 210, 180, 145]
np.random.seed(0)
orders = np.random.randint(50, 500, size=50)

print("Total Revenue:", sum(revenue))
print("Total Expenses:", sum(expenses))
print("Total Profit:", sum(profit))
print("Category Sales:", dict(zip(cats, cat_sales)))

fig, axes = plt.subplots(2, 2, figsize=(10, 7))
fig.suptitle("Executive Business Analytics Dashboard", fontsize=14, fontweight="bold")

axes[0, 0].plot(months, revenue, marker="o", label="Revenue")
axes[0, 0].plot(months, expenses, marker="s", label="Expenses")
axes[0, 0].set_title("Monthly Revenue vs Expenses")
axes[0, 0].legend()
axes[0, 0].grid(True, linestyle="--", alpha=0.5)

axes[0, 1].scatter(ad_spend, profit, color="green", label="Profit")
axes[0, 1].set_title("Ad Spend vs Profit")
axes[0, 1].set_xlabel("Ad Spend")
axes[0, 1].set_ylabel("Profit")
axes[0, 1].legend()
axes[0, 1].grid(True, linestyle="--", alpha=0.5)

axes[1, 0].bar(cats, cat_sales, color=["#4c72b0", "#55a868", "#c44e52", "#8172b2"], label="Sales")
axes[1, 0].set_title("Category-wise Sales")
axes[1, 0].set_ylabel("Sales")
axes[1, 0].legend()

axes[1, 1].hist(orders, bins=8, color="orange", edgecolor="black", label="Orders")
axes[1, 1].set_title("Order Value Distribution")
axes[1, 1].set_xlabel("Order Value")
axes[1, 1].legend()

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("dashboard.png", dpi=150)
plt.show()
plt.close()
