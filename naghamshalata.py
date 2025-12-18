import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

#Question 1.1
# טעינת הנתונים מתוך הקובץ
df = pd.read_csv('NY-House-Dataset.csv')

# הצגת חמש השורות הראשונות
print("חמש השורות הראשונות:")
print(df.head())

#Question 1.2
# בדיקת מבנה הנתונים
print("מספר השורות והעמודות:")
print(df.shape)

print("שמות העמודות וסוגי הנתונים:")
print(df.dtypes)

#Question 1.3
# חישוב ערכים חסרים
print("כמות הערכים החסרים בכל עמודה:")
print(df.isnull().sum())

# אם יש ערכים חסרים בעמודת PRICE, מילוי בממוצע
if 'PRICE' in df.columns and df['PRICE'].isnull().sum() > 0:
    df['PRICE'].fillna(df['PRICE'].mean(), inplace=True)
    print("ערכים חסרים בעמודת PRICE מולאו בממוצע המחירים.")

#Question 2.1
# חישוב המחיר הממוצע לפי סוג נכס (TYPE)
average_price_by_type = df.groupby("TYPE")["PRICE"].mean()
print("המחיר הממוצע לפי סוג נכס:")
print(average_price_by_type)

# חישוב השטח הממוצע של נכסים עם 3 חדרי שינה
if 'BEDS' in df.columns:
    avg_area_3_bed = df[df["BEDS"] == 3]["PROPERTYSQFT"].mean()
    print(f" השטח הממוצע של נכסים עם 3 חדרי שינה: {avg_area_3_bed}")

#Question 2.2
# מציאת הנכס היקר ביותר והצגת פרטיו
most_expensive_property = df.loc[df["PRICE"].idxmax()]
print("הנכס היקר ביותר:")
print(most_expensive_property)

# מציאת המחיר הנמוך ביותר של נכס בברוקלין (LOCALITY = "Brooklyn")
if "LOCALITY" in df.columns:
    brooklyn_properties = df[df["LOCALITY"] == "Brooklyn"]
    cheapest_in_brooklyn = brooklyn_properties.loc[brooklyn_properties["PRICE"].idxmin()]
    print("הנכס הנמוך ביותר בברוקלין:")
    print(cheapest_in_brooklyn)

#Question 2.3
# חישוב המחיר הממוצע למ"ר (PRICE/PROPERTYSQFT) לכל נכס
df["PRICEPERSQFT"] = df["PRICE"] / df["PROPERTYSQFT"]
print("מחיר ממוצע למ״ר לכל נכס:")
print(df[["TYPE", "PRICEPERSQFT"]].head())

# חישוב השכונה עם המחיר הממוצע למ"ר הגבוה ביותר
highest_price_locality = df.groupby("LOCALITY")["PRICEPERSQFT"].mean().idxmax()
print(" השכונה עם המחיר הממוצע למ״ר הגבוה ביותר: ")
print(highest_price_locality)

#Question 3.1
#יצירת עמודה חדשה (PRICE_PER_SQFT) מחיר למ"ר
df["PRICE_PER_SQFT"] = df["PRICE"] / df["PROPERTYSQFT"]
print(" עמודה חדשה (PRICE_PER_SQFT):")
print(df["PRICE_PER_SQFT"])

#Question 3.2
#יצירת עמודה חדשה (PRICE_CATEGORY)
def PRICE_CATEGORY(price):
    if price < 500000:
        return "Low"
    elif 500000 <= price <= 1000000:
        return "Medium"
    else:
        return "High"

df['PRICE_CATEGORY'] = df['PRICE'].apply(PRICE_CATEGORY)
print("PRICE_CATEGORY:")
print(df['PRICE_CATEGORY'])

#Question 3.3
# נכסים במנהטן עם מחיר למ"ר גבוה מ-5000 דולר
if "LOCALITY" in df.columns:
    expensive_manhattan = df[(df["LOCALITY"] == "Manhattan") & (df["PRICE_PER_SQFT"] > 5000)]
    print("נכסים יקרים במנהטן עם מחיר למ״ר מעל 5,000 דולר:")
    print(expensive_manhattan)

#Question 4.1
# נכסים עם יותר מ-4 חדרי שינה ומחיר נמוך מ-1,000,000 דולר
filtered_beds_price = df[(df["BEDS"] > 4) & (df["PRICE"] < 1000000)]
print("נכסים עם יותר מ-4 חדרי שינה ומחיר נמוך מ-1,000,000 דולר:")
print(filtered_beds_price)

# נכסים עם שטח גדול מ-2,000 מ"ר ומחיר מעל 2,000,000 דולר
Properties_large_expensive = df[(df["PROPERTYSQFT"] > 2000) & (df["PRICE"] > 2000000)]
print("נכסים עם שטח גדול מ-2,000 מ״ר ומחיר מעל 2,000,000 דולר:")
print(Properties_large_expensive)

#Question 4.2
# מיון הנכסים לפי מחיר בסדר יורד והצגת עשרת הראשונים
sorted_by_price = df.sort_values(by="PRICE", ascending=False).head(10)
print("עשרת הנכסים היקרים ביותר:")
print(sorted_by_price)

# מיון הנכסים לפי מספר חדרי שינה בסדר עולה
sorted_by_beds = df.sort_values(by="BEDS", ascending=True)
print("נכסים מסודרים לפי מספר חדרי שינה (בסדר עולה):")
print(sorted_by_beds)

#Question 5.1
# מציאת השכונה שבה מספר הנכסים למכירה הוא הגבוה ביותר
most_properties_neighborhood = df["LOCALITY"].value_counts().idxmax()
print("השכונה עם מספר הנכסים למכירה הגבוה ביותר:")
print(most_properties_neighborhood)

# חישוב מחיר הנכס הממוצע בכל שכונה ואת השכונה עם המחיר הגבוה ביותר
average_price_by_neighborhood = df.groupby("LOCALITY")["PRICE"].mean()
most_expensive_neighborhood = average_price_by_neighborhood.idxmax()
print(average_price_by_neighborhood)
print("השכונה עם המחיר הממוצע הגבוה ביותר:")
print(most_expensive_neighborhood)

#Question 5.2
# מציאת סוג הנכס הנפוץ ביותר
most_common_property_type = df["TYPE"].value_counts().idxmax()
print("סוג הנכס הנפוץ ביותר:")
print(most_common_property_type)

# חישוב המחיר הממוצע לכל סוג נכס
average_price_by_type = df.groupby("TYPE")["PRICE"].mean()
print("מחיר הממוצע לכל סוג נכס:")
print(average_price_by_type)

#Question 5.3
# יצירת עמודה בשם ADJUSTED_PRICE
def ADJUSTED_PRICE(row):
    if row["LOCALITY"] == "Brooklyn":
        return row["PRICE"] * 0.9
    elif row["LOCALITY"] == "Manhattan":
        return row["PRICE"] * 1.15
    else:
        return row["PRICE"]
df["ADJUSTED_PRICE"] = df.apply(ADJUSTED_PRICE, axis=1)
print("יצירת עמודה בשם ADJUSTED_PRICE:")
print(df["ADJUSTED_PRICE"])

#Question 6.1
# הצגת חמשת הנכסים היקרים ביותר
top_5_expensive = df.nlargest(5, "PRICE")
print("חמשת הנכסים היקרים ביותר:")
print(top_5_expensive)

#Question 6.2
# יצירת טבלת סיכום לפי קטגוריות מחיר
price_category_summary = df["PRICE_CATEGORY"].value_counts().reset_index()
price_category_summary.columns = ["PRICE_CATEGORY", "COUNT"]
print("טבלת סיכום של קטגוריות מחירים:")
print(price_category_summary)

#Question 6.3
#חישוב קורלציה בין שטח הנכס למחיר
correlation = df["PROPERTYSQFT"].corr(df["PRICE"])
print("מקדם המתאם (Correlation) בין שטח הנכס למחיר:")
print(correlation)

#Question 7.1
# חישוב המחיר הממוצע לכל סוג נכס (TYPE) בכל שכונה (LOCALITY)
average_price_by_type_locality = df.groupby(["LOCALITY", "TYPE"])["PRICE"].mean().reset_index()
print("מחיר ממוצע לפי סוג נכס ושכונה:")
print(average_price_by_type_locality)

condo_prices = df[df["TYPE"] == "Condo for sale"].groupby("LOCALITY")["PRICE"].mean()
most_expensive_condo_locality = condo_prices.idxmax()
print("השכונה שבה נכסי Condo הם היקרים ביותר:")
print(most_expensive_condo_locality)

#Question 7.2
# LOCATION_CATEGORY הוספת עמודה חדשה
def categorize_location(locality):
    if locality in ["Manhattan", "Brooklyn"]:
        return "Urban"
    else:
        return "Suburban"

df["LOCATION_CATEGORY"] = df["LOCALITY"].apply(categorize_location)
print("יצירת עמודה בשם LOCATION_CATEGORY:")
print(df["LOCATION_CATEGORY"])

# חישוב המחיר הממוצע לכל קטגוריית מיקום (Urban / Suburban)
average_price_by_location_category = df.groupby("LOCATION_CATEGORY")["PRICE"].mean().reset_index()
print("מחיר ממוצע לכל קטגוריית מיקום:")
print(average_price_by_location_category)

#Question 7.3
# מציאת הקואורדינטות (LATITUDE, LONGITUDE) של הנכס היקר ביותר בכל שכונה
most_expensive_in_each_locality = df.loc[df.groupby("LOCALITY")["PRICE"].idxmax(), ["LOCALITY", "LATITUDE", "LONGITUDE", "PRICE"]]
print("הקואורדינטות של הנכס היקר ביותר בכל שכונה:")
print(most_expensive_in_each_locality)

#Question 8.1
# חישוב המחיר הממוצע לפי קטגוריות גודל נכס
def size_category(surface):
    if surface <= 1000:
        return "Small"
    elif 1000 < surface <= 2000:
        return "Medium"
    else:
        return "Large"

df["SIZE_CATEGORY"] = df["PROPERTYSQFT"].apply(size_category)

average_price_by_size = df.groupby("SIZE_CATEGORY")["PRICE"].mean().reset_index()
print("מחיר ממוצע לפי קטגוריית גודל:")
print(average_price_by_size)

#Question 8.2
# בדיקת מתאם בין מספר חדרים למחיר
correlation_beds_price = df["BEDS"].corr(df["PRICE"])
print("מקדם המתאם בין מספר חדרים למחיר:")
print(correlation_beds_price)

#גרף פיזור בין מספר חדרים למחיר
plt.figure(figsize=(14, 6))
plt.scatter(x=df["BEDS"], y=df["PRICE"])
plt.title("Effect of number of rooms on price")
plt.xlabel("Number of rooms")
plt.ylabel("price")
plt.show()

#Question 8.3
#השוואת המחיר הממוצע בין מנהטן לברוקלין
manhattan_avg_price = df[df["LOCALITY"] == "Manhattan"]["PRICE"].mean()
brooklyn_avg_price = df[df["LOCALITY"] == "Brooklyn"]["PRICE"].mean()
print("המחיר הממוצע במנהטן:")
print(manhattan_avg_price)
print("המחיר הממוצע בברוקלין:")
print(brooklyn_avg_price)

#Question 9.1
# יצירת תאריך התחלתי
start_date = datetime(2020, 1, 1)

# יצירת עמודת DATE שתתחיל ב-1 בינואר 2020 ותתקדם יום אחר יום עבור כל שורה
df["DATE"] = [start_date + timedelta(days=i) for i in range(len(df))]
print("עמודת DATE שנוספה:")
print(df[["DATE"]].head(4802))

#Question 9.2
# המרה לפורמט חודש-שנה ושמירה בעמודת MONTH_YEAR
df["MONTH_YEAR"] = df["DATE"].dt.to_period("M").astype(str)
print("עמודת MONTH_YEAR שנוספה:")
print(df[["DATE", "MONTH_YEAR"]].head(4802))

#Question 9.3
# חישוב המחיר הממוצע לכל חודש
average_price_by_month = df.groupby("MONTH_YEAR")["PRICE"].mean().reset_index()
average_price_by_month.columns = ["MONTH_YEAR", "AVG_PRICE"]
print("מחיר ממוצע לכל חודש:")
print(average_price_by_month)

#Question 9.4
#גרף מגמות מחירים לאורך זמן
plt.figure(figsize=(16, 6))  # הרחבת הגרף כדי למנוע חפיפה
plt.plot(average_price_by_month["MONTH_YEAR"], average_price_by_month["AVG_PRICE"], marker='o')
plt.xticks(ticks=range(0, len(average_price_by_month), 5),
           labels=average_price_by_month["MONTH_YEAR"].iloc[::5], rotation=45)
plt.title("Real estate price trend over time")
plt.xlabel("Month and year")
plt.ylabel("Average price")
plt.grid(True)
plt.tight_layout()  # סידור התצוגה למניעת חפיפה
plt.show()

#Question 10.1
#חישוב הציון (Score) לנכס
# הנוסחה: (BATH + BEDS) * PRICE / PROPERTYSQFT
df["SCORE"] = ((df["BATH"] + df["BEDS"]) * df["PRICE"]) / df["PROPERTYSQFT"]
# מציאת הנכס עם הציון הגבוה ביותר
best_property = df.loc[df["SCORE"].idxmax()]
print("הנכס עם הציון הטוב ביותר:")
print(best_property)

#Question 10.2
# מציאת נכסים עם מחיר למ"ר הגבוה מהממוצע בשכונה
df["PRICE_PER_SQFT"] = df["PRICE"] / df["PROPERTYSQFT"]
average_price_per_sqft_by_locality = df.groupby("LOCALITY")["PRICE_PER_SQFT"].mean().reset_index()
df = pd.merge(df, average_price_per_sqft_by_locality, on="LOCALITY", suffixes=("", "_AVG"))
profitable_investments = df[df["PRICE_PER_SQFT"] > df["PRICE_PER_SQFT_AVG"]]
print("נכסים עם מחיר למ״ר הגבוה מהממוצע בשכונה:")
print(profitable_investments)

#Question 10.3
# הוספת עמודה PROPERTY_RANK שמדרגת את הנכסים לפי המחיר בסדר יורד
df["PROPERTY_RANK"] = df["PRICE"].rank(ascending=False, method="dense").astype(int)
print("דירוג נכסים לפי מחיר (PROPERTY_RANK):")
print(df[["LOCALITY", "PRICE", "PROPERTY_RANK"]])

#Question 11.1
# מציאת נכסים עם מחיר למ"ר קטן ב-30% מהמחיר הממוצע בשכונה
df["PRICE_PER_SQFT"] = df["PRICE"] / df["PROPERTYSQFT"]
average_price_per_sqft = df.groupby("LOCALITY")["PRICE_PER_SQFT"].mean().reset_index()
average_price_per_sqft.columns = ["LOCALITY", "AVG_PRICE_PER_SQFT"]
df = pd.merge(df, average_price_per_sqft, on="LOCALITY")

discounted_properties = df[df["PRICE_PER_SQFT"] < 0.7 * df["AVG_PRICE_PER_SQFT"]]
print("נכסים עם מחיר למ״ר קטן ב-30% מהמחיר הממוצע בשכונה:")
print(discounted_properties)

#Question 11.2
# הוספת עמודת RENTAL_YIELD שמייצגת הכנסה שנתית מהשכרה ביחס למחיר הנכס (הנחה שההכנסה היא 5% מהמחיר)
df["RENTAL_YIELD"] = (0.05 * df["PRICE"]) / df["PRICE"]
df["RENTAL_YIELD"] = df["RENTAL_YIELD"].apply(lambda x: f"{x:.2%}")  # הצגת הנתון באחוזים
print("חישוב החזר השקעה (RENTAL_YIELD):")
print(df[["LOCALITY", "PRICE", "RENTAL_YIELD"]])

#Question 11.3
# חישוב הכנסה ממוצעת מהשכרה לנכסים במנהטן לעומת ברוקלין
manhattan_average_income = df[df["LOCALITY"] == "Manhattan"]["PRICE"].mean() * 0.05
brooklyn_average_income = df[df["LOCALITY"] == "Brooklyn"]["PRICE"].mean() * 0.05
print("הכנסה שנתית ממוצעת מהשכרה במנהטן:")
print(manhattan_average_income)
print("הכנסה שנתית ממוצעת מהשכרה בברוקלין:")
print(brooklyn_average_income)

#Question 12.1
# בדיקת השפעת סוג הנכס על המחיר
average_price_by_type = df.groupby("TYPE")["PRICE"].mean().reset_index()
average_price_by_type.columns = ["TYPE", "AVG_PRICE"]
print("מחיר ממוצע לפי סוג נכס:")
print(average_price_by_type)

# גרף המחשת השפעת סוג הנכס על המחיר
plt.figure(figsize=(12, 6))
plt.bar(average_price_by_type["TYPE"], average_price_by_type["AVG_PRICE"], color='skyblue')
plt.title("The impact of property type on price")
plt.xlabel("Property type")
plt.ylabel("Average price")
plt.xticks(rotation=45)
plt.show()

#Question 12.2
#מציאת נכסים עם שטח מעל 2,500 רגל מרובע במחיר נמוך מהממוצע לשטח זה
large_properties = df[df["PROPERTYSQFT"] > 2500]
average_price_large_properties = large_properties["PRICE"].mean()
affordable_large_properties = large_properties[large_properties["PRICE"] < average_price_large_properties]
print("נכסים גדולים במחיר נמוך מהממוצע לנכסים עם שטח מעל 2,500 רגל מרובע:")
print(affordable_large_properties)

#Question 13.1
#דו"ח מחירים לפי קטגוריה
price_summary_by_type = df.groupby("TYPE")["PRICE"].agg(["mean", "min", "max"]).reset_index()
price_summary_by_type.columns = ["TYPE", "AVG_PRICE", "MIN_PRICE", "MAX_PRICE"]
print("דו\"ח מחירים לפי סוג נכס:")
print(price_summary_by_type)

#Question 13.2
#דו"ח מחירים לפי מיקום
price_summary_by_locality = df.groupby("LOCALITY")["PRICE"].agg(["mean", "min", "max"]).reset_index()
price_summary_by_locality.columns = ["LOCALITY", "AVG_PRICE", "MIN_PRICE", "MAX_PRICE"]
print("דו\"ח מחירים לפי מיקום:")
print(price_summary_by_locality)

#Question 13.3
# גרף עוגה המראה את החלוקה של סוגי הנכסים
plt.figure(figsize=(12, 8))
df["TYPE"].value_counts().plot.pie(autopct='%1.1f%%')
plt.title("Distribution of asset types")
plt.ylabel("")
plt.show()

#גרף קו המציג את מגמת המחירים לאורך הזמן
plt.figure(figsize=(16, 6))  # הרחבת הגרף כדי למנוע חפיפה
plt.plot(average_price_by_month["MONTH_YEAR"], average_price_by_month["AVG_PRICE"], marker='o')
plt.xticks(ticks=range(0, len(average_price_by_month), 5),
           labels=average_price_by_month["MONTH_YEAR"].iloc[::5], rotation=45)
plt.title("Real estate price trend over time")
plt.xlabel("Month and year")
plt.ylabel("Average price")
plt.grid(True)
plt.tight_layout()  # סידור התצוגה למניעת חפיפה
plt.show()
