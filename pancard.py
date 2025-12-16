import pandas as pd
import re

df=pd.read_excel('pan dataset.xlsx')
print(df.head(10))
print(len(df))
total_records=len(df)

# data cleaning

df['Pan_Numbers']=df['Pan_Numbers'].astype('string').str.strip().str.upper()
print(df.head(10))
df=df.replace({'Pan_Numbers':''},pd.NA).dropna(subset='Pan_Numbers')
print(len(df))
print("unique values ",df['Pan_Numbers'].nunique())
df=df.drop_duplicates(subset='Pan_Numbers',keep='first')
print("after removing duplicates",len(df))

# data validation

def has_adjacent(pan):
    for i in range(len(pan)-1):
        if pan[i]==pan[i+1]:
            return True
    return False


def is_sequencial(pan):
    for i in range(len(pan)-1):
        if ord(pan[i+1])-ord(pan[i]) != 1:
            return False
    return True



def is_valid(pan):
    if len(pan)!=10:
        return False
    if has_adjacent(pan):
        return False
    if is_sequencial(pan):
        return False
    if not re.match(r'^[A-Z]{5}[0-9]{4}[A-Z]$',pan):
        return False
    return True
df['status']=df['Pan_Numbers'].apply(lambda x: "Valid" if is_valid(x) else "Invalid")
print(df.head(10))

valid_count=(df['status']=='Valid').sum()
invalid_count=(df['status']=='Invalid').sum()
print("Total records= ",total_records)
print("Valid records= ",valid_count)
print("Invalid records= ",invalid_count)
missing_records=total_records-(valid_count+invalid_count)
print("Missing records= ",missing_records)

with pd.ExcelWriter('pan result.xlsx') as writer:
    df.to_excel(writer,sheet_name="Pan validations",index=False)



















