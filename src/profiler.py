
def profile_data(df):
    s = df.shape
    col = df.columns.to_list()
    types = df.dtypes.to_dict()
    
    null = df.isnull().sum().to_dict()
    dup = int(df.duplicated().sum())
    result = {"Rows":s[0],
              "Columns":s[1],
                "Column Names" : col,
                  "Data Types": types,
                    "Number of nulls": null,
                      "Number of duplicates": dup}
    return result
