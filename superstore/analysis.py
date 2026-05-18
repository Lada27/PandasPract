from pandas import read_csv, DataFrame
import pandas as pd


# Загрузка и первичный осмотр данных
data = read_csv('SampleSuperstore.csv')

print("Просмотр первых и последних строк из датафрейма")

print(data.head())
print("\n")
print(data.tail())
print("\n")

print("Просмотр размера данных")
print(data.shape)
print("\n")

print("Просмотр типа данных")
print(data.dtypes)
print("\n")

print("Просмотр статистики по числовым колонкам")
print(data.describe())
print("\n")

print("Проверка на пропуски")
print(data.isnull().sum())
print("\n")


# Очистка данных

print("Просмотр дубликатов и их удаление")
duplecated_strs = data[data.duplicated(keep=False)]
print(duplecated_strs)
data = data.drop_duplicates()
print("\n")


print("Конвертация типа столбца")
data["Quantity"] = data["Quantity"].astype("string") # для практики
data["Quantity"] = pd.to_numeric(data["Quantity"]) # можно использовать downcast='integer' для автоматического подбора минимального целочисленного типа
print(f'Quantity dtype is - {data["Quantity"].dtype}')
print("\n")

print("Sales with profit >= 100")
# high_profit = data.query("Profit >= 100")
# high_profit = data.loc[data["Profit"] >= 100, ["City", "Sales", "Profit"]]
high_profit = data[data["Profit"] >= 100]
print(high_profit)
print("\n")


print("Заказы мебели с убытком ")
# furniture_loss = data.loc[(data["Profit"] <0) & (data["Category"] == "Furniture")]
# furniture_loss = data.query('Profit <0 & Category == "Furniture"')

furniture_loss = data[(data["Profit"] <0) & (data["Category"] == "Furniture")]
print(furniture_loss)


print("Только определенные колонки ")
# print(data.loc[ 1:100,["City","Sales", "Profit"]])
# # print(data.loc[ 1:100,["City","Sales", "Profit"]])
print(data.loc[ 10:20, :])


print("Сумма скидки:\n")
data["Discont_Amount"] = data["Discount"] * data["Sales"]
data["Profit_Margin"] = data["Profit"] / data["Sales"] * 100

def category(sales) -> str:
    if (sales < 100):
        return "low"
    elif (sales < 500):
        return "medium"
    else:
        return "high"
    
data["Sales_Category"] = data["Sales"].apply(category)
print(data[["Sub-Category", "Discont_Amount", "Profit_Margin", "Sales_Category"]])


print("Сумма продаж по регионам: \n")
sales_by_region = data.groupby(by="Region")["Sales"].sum()
print(sales_by_region)


print("Сумма продаж и прибыли по категориям: \n")
category_stats = data.groupby(by="Category")[["Sales", "Profit"]].sum().round(2)
print(category_stats)


print("Средняя прибыль по подкатегориям: \n")
subcat_profit = data.groupby(by="Sub-Category")["Profit"].mean().sort_values(ascending=False)
print(subcat_profit)


print("Сумма, среднее и кол-во по подкатегориям: \n")
# agg_result = data.groupby(by="Sub-Category").agg({
#     "Sales" :  ['sum', 'mean'],
#     "Profit" : ["sum", 'min']
#      })
agg_result = data.groupby(by="Sub-Category")["Profit"].agg(['sum', 'mean', 'count'])
print(agg_result)


print("Размах макс-мин: \n")
def range_func(s):
    return s.max() - s.min()
sales_range = data.groupby(by="Category")["Sales"].agg(["max", "min", range_func])
print(sales_range)


print("Сводная таблица продажи по регионам и категориям: \n")
pivot_sales = pd.pivot_table(data, 
                             values={"Sales", "Profit"},
                             index="Region",
                             columns="Category",
                             aggfunc="sum",
                             fill_value=0,
                             margins=True,
                             margins_name="Total"
                             )
print(pivot_sales)


print("Сводная таблица продажи по регионам и сегментам: \n")
simple_pivot = pd.pivot_table(
    data,
    values="Sales",
    index="Segment",
    columns="Region",
    aggfunc="sum"

)
print(simple_pivot)
with pd.ExcelWriter("Sales_report.xlsx") as writer:
    simple_pivot.to_excel(writer, sheet_name="sales_by_region_and_segment")
    pivot_sales.to_excel(writer, sheet_name="sales_by_region_and_category")

print("Перебор значений в цикле: \n")
for idx, row in data.head(5).iterrows():
    print(f'Строка {idx}: Продажи - {row["Sales"]} Выручка - {row["Profit"]}')


print("Создание колонки с удвоенной выручкой: \n")
data["Profit X2"] = data["Profit"].apply(lambda x: x * 2)
print(data[["Category", "Profit", "Profit X2"]].head())

print("Удаление созданной колонки: \n")
data.drop("Profit X2", inplace=True, axis=1)


print("Сортировка по прибыли: \n")
df_sorted = data.sort_values(by="Profit", ascending=False)
print(df_sorted[["Sales", "Profit"]].head())


print("Сортировка по региону и убыванию продаж: \n")
df_sorted = data.sort_values(by=["Region", "Sales"], ascending=[True,False])
print(df_sorted[["Region","Sales", "Profit"]].head(100))

data.to_csv("CleanedData.csv", index=False)

data['city lower'] = data["City"].str.lower()
print(data[["City", "city lower"]].head())
print("\n")

data["Ship Type"] = data["Ship Mode"].str.split().str[0]
print(data[["Ship Mode", "Ship Type"]].head())