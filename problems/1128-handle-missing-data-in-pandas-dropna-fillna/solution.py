import pandas as pd

def solution(df):
    
    df = df.dropna(axis = 1 , thresh = len(df)*0.5) 
    df = df.dropna(axis = 0 , thresh = len(df.columns)*0.5)
    for col in df.columns :
        if pd.api.types.is_numeric_dtype(df[col]) :
            df[col] = df[col].fillna(df[col].mean())
        else :
            df[col] = df[col].fillna(df[col].mode().iloc[0])
    return df.reset_index(drop = True)
