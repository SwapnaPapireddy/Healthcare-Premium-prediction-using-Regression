import pandas as pd
df = pd.read_excel("premiums.xlsx")
df_young = df[df.Age<=25]
df_rest = df[df.Age>25]
df_young.to_excel("premiums_young.xlsx", index = False)
df_rest.to_excel("premiums_rest.xlsx", index=False)

