# STOCK PORTFOLIO TRACKER
stock_prices={
    "AAPL":200,
    "TSLA":250,
    "MSFT":280,
    "GOOGL":180
} 
total_investment=0
portfolio={}
print("These are the Available stocks: "", ".join(stock_prices.keys()))
while True:
    stock=input("\n Enter stock names and type done to finish: ").upper()
    if stock=="DONE":
        break
    if stock not in stock_prices:
        print("\n Stock not found! choose from available stock")
        continue
    quantity=int(input("Enter quantity: "))
    value=stock_prices[stock]*quantity
    total_investment+=value
    portfolio[stock]=quantity
    print(f"{stock} investment value: ₹ {value}")
print("\n portfolio Summary: ")
for stock ,qty in portfolio.items():
        print(f"{stock}: {qty} shares")
        print(f"\n Total investment value: ₹{total_investment}")
        save=input("\n DO you want to savee the file ? (Yes/No): ").lower()
        if save=="yes":
             with open("portfolio.txt","w",encoding="utf-8") as file:
                  file.write("stock portfolio summary\n")
                  for stock,qty in portfolio.items():
                       value=stock_prices[stock]*qty
                       file.write(f"{stock}-{qty} shares - ₹{value}\n")
                       file.write(f"Total investement: ₹{total_investment}")
                  print("portfolio saved to portfolio.txt")   