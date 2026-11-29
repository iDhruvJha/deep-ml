import pandas as pd

def solution(df1, df2, df3):
    result = pd.merge(df1,df2, on = 'emp_id' , how = 'inner')
    hehe = pd.merge(result,df3, on = 'emp_id' , how = 'left')
    return hehe.reset_index(drop = True)