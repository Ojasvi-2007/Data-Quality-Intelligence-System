def dup_analysis(df):
    dup_num = int(df.duplicated().sum())
    rows = df.shape[0]
    dup_per = round((dup_num/rows)*100,2)

    result = {"Duplicates Count": dup_num,
              "Duplicates Percent" : dup_per}
    return result 