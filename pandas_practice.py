
import pandas as pd
# =========================
# SERIES
# =========================9
data = [100, 102, 104, 201, 105, 210]
series = pd.Series(data, index=["a", "b", "c", "d", "e", "f"])
print(series.loc["a"])
series.loc["c"] = 200
print(series.iloc[2])  # For integer location
print(series[series >= 200])

# Creating a Series from a dictionary
calories = {
    "Day 1": 1750,
    "Day 2": 2100,
    "Day 3": 1700
}
series1 = pd.Series(calories)
print(series1)

# =========================
# DATA FRAMES
# =========================

data = {
    "Name": ["Ishika", "Samyak", "Prisha"],
    "Age": [18, 19, 5]
}
df = pd.DataFrame(
    data,
    index=["Member 1", "Member 2", "Member 3"]
)
print(df)

# Adding a new column

df["Gender"] = ["Female", "Male", "Female"]
print(df)

# Adding a new row

new_row = pd.DataFrame(
    [{"Name": "Kush", "Age": 14, "Gender": "Female"}],
    index=["Member 4"]
)
df = pd.concat([df, new_row])
print(df)

# =========================
# IMPORTING DATA
# =========================

df1 = pd.read_csv("data.csv", index_col="Name")
print(df1)

# Accessing columns

print(df1.index)
print(df1["Height"].to_string())

# Accessing rows

print(df1.loc["Pikachu"])
print(df1.loc["Pikachu":"Moltres"])

# Exercise: Search for a Pokemon

pokemon = input("Enter a Pokemon name: ")
try:
    print(df1.loc[pokemon])
except KeyError:
    print(f"{pokemon} not found")

# =========================
# FILTERING
# =========================
# Tall Pokemon
tall_pokemon = df1[df1["Height"] >= 2]
print(tall_pokemon)

# Water-type Pokemon

water_pokemon = df1[
    (df1["Type1"] == "Water") |
    (df1["Type2"] == "Water")
]
print(water_pokemon)

# Fire and Flying Pokemon

ff_pokemon = df1[
    (df1["Type1"] == "Fire") &
    (df1["Type2"] == "Flying")
]
print(ff_pokemon)

# =========================
# AGGREGATE FUNCTIONS
# =========================

# Aggregate functions reduce a set of values
# into a single summary value.
# Often used with groupby().

print(df1.mean(numeric_only=True))
print(df1.sum(numeric_only=True))
print(df1.min(numeric_only=True))
print(df1.max(numeric_only=True))
print(df1.count())

# Aggregate functions on a single column

print(df1["Height"].mean())
print(df1["Height"].sum())
print(df1["Height"].min())
print(df1["Height"].max())
print(df1["Height"].count())

# =========================
# GROUPBY
# =========================

group = df1.groupby("Type1")
print(group["Height"].mean())
print(group["Height"].sum())
print(group["Height"].min())
print(group["Height"].max())

# =========================
# DATA CLEANING
# =========================
# Removing irrelevant columns

df1 = df1.drop(columns=["Legendary"])
print(df1)

# Removing rows with missing Type2 values

df1 = df1.dropna(subset=["Type2"])
print(df1)

# Alternative: Filling missing Type2 values
# Use this instead of dropna() if you want
# to retain rows with missing Type2.
# df1 = df1.fillna({"Type2": "None"})
# Replacing values in a column
df1["Type1"] = df1["Type1"].replace({
    "Grass": "GRASS",
    "Fire": "FIRE"
})
print(df1)
# =========================
# REMOVING DUPLICATES
# =========================
df1 = df1.drop_duplicates()
print(df1)
