import pandas as pd
#Loading excel file in csv format
df=pd.read_csv("E:\Indian_Airlines_Dataset.csv")
print(df)

#cleaning null values
df["Passengers"]=df["Passengers"].fillna(0)
df["Seat_Capacity"]=df["Seat_Capacity"].fillna(0)
df["Customer_Rating"]=df["Customer_Rating"].fillna(df["Customer_Rating"].mean())
df["Estimated_Profit_INR"]=df["Estimated_Profit_INR"].fillna(0)

#KPI
total_passengers=df["Passengers"].sum()
total_capacity=df["Seat_Capacity"].sum()
avg_rating=df["Customer_Rating"].mean()
total_profit=df["Estimated_Profit_INR"].sum()
avg_profit=total_profit/total_passengers if total_passengers!=0 else 0
load_factor=total_passengers/total_capacity*100 if total_capacity!=0 else 0
total_flights=len(df)

#Best Airline
best_airline=df.groupby("Airline")["Passengers"].sum().idxmax()

print("INDIAN AIRLINES KPI DASHBOARD")
print(f"✈️  Total Passengers : {total_passengers:,.0f}")
print(f"💺  Total Capacity   : {total_capacity:,.0f}")
print(f" 💵  Total Profit     : Rs.{total_profit:,.0f}")
print(f"🛫  Total Flights    : {total_flights:,}")
print(f"⭐  Avg Rating       : {avg_rating:.2f}")
print(f"📊  Load Factor %    : {load_factor:.2f}%")
print(f"🏆  Best Airline : {best_airline}")

#Saving KPI DASHBOARD to csv
kpi_df = pd.DataFrame({
    'KPI': ['Total Passengers', 'Total Capacity', 'Avg Rating', 'Total Profit', 'Load Factor %', 'Total Flights'],
    'Value': [total_passengers, total_capacity, round(avg_rating, 2), total_profit, round(load_factor, 2), total_flights]
})
kpi_df.to_csv('KPI_Summary.csv', index=False)
print("\n✅ KPI_Summary.csv saved!")