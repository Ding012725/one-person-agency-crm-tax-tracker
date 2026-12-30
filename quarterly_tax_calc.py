def tax_reserve(revenue, expenses, tax_rate=0.25):
    net = max(0, revenue - expenses)
    print(f"Net Profit: ${net:,.2f} | Recommended Tax Set-Aside: ${net * tax_rate:,.2f}")

if __name__ == "__main__":
    tax_reserve(64800, 12000)
