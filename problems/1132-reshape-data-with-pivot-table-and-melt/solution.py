import pandas as pd

def solution(df):
    temp = df.pivot_table(
        index = 'date' ,
        columns = 'product' ,
        values = 'sales' ,
        aggfunc = 'sum' ,
        fill_value = 0
    )
    result = temp.reset_index().melt(
        id_vars = 'date' ,
        var_name = 'product' ,
        value_name = 'sales'
    )
    result = result.sort_values(
        by = ['date','product']
    ).reset_index(drop = True)
    return result