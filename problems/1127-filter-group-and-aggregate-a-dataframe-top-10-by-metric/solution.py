import pandas as pd

def solution(df):
    df = df[df['status'] == 'completed']
    result = df.groupby('region')['amount'].sum().reset_index()
    result = result.nlargest(10,'amount').reset_index(drop = True)
    return result 