import pandas as pd
import plotext as plt
from pandas import DataFrame

df = pd.read_csv("titanic.csv")

# Проверка какие колонки содержат пустые значения
print(df.isnull().sum())

# создание колонки с размером семьи
df["FamilySize"] = df['SibSp'] + df["Parch"] +1
print(df[["Name", "Age", "Sex", "Survived", "FamilySize"]])

# Статистика смертности по титулу
df["Title"] = df['Name'].str.extract(" ([A-Za-z]+)\.")
print(df.groupby(by="Title")["Survived"].mean().sort_values())
print("\n")


# кол-во умерших и выживших
survived = (df["Survived"] == 1).sum()
dead = (df["Survived"] == 0).sum()
print(f'Выжило: {survived}')
print((f'Погибло: {dead}\n'))

# Статистика смертности по полу
print(df.groupby(by="Sex")["Survived"].sum())

# смертность у женщин
print(f'\nВыжило женщин: {((df["Survived"] == 1) & (df["Sex"] == "female")).sum()}')
print((f'Погибло женщин: {((df["Survived"] == 0) & (df["Sex"] == "female")).sum()}'))

# смертность в долях
print("\nДоля умерших")
def dead(pct):
    return 1 - pct

dead_pct = (df.groupby(by="Sex")["Survived"].mean().apply(dead) * 100).round(2)
print(dead_pct)

# рисуем диаграмму столбчатую
plt.simple_bar(
    dead_pct.index.tolist(),
    dead_pct.values.tolist(),
    title="Выживаемость по полу"
)
plt.show()
plt.clear_data()

print("\nДоля выживших")
print((df.groupby(by="Sex")["Survived"].mean() * 100).round(2))


# доля выживших по классу билета
class_survival = (df.groupby(by="Pclass")["Survived"].mean() * 100 ).round(2)
plt.scatter(
    class_survival.index.tolist(),
    class_survival.values.tolist()
)
plt.show()
plt.clear_data()
