import pandas as pd

data={
    "name ":["Abhi", "Astitva","Aradhya"],
    "age":[30,27,26]
}

df = pd.DataFrame(data)

#  print("Hello, World!")
df = pd.read_csv("test.csv")
#  df = pd.read_csv("data")

print(df)
