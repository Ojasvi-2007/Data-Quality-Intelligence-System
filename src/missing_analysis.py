def missing_value_analysis(df):
    null_in_each_col = df.isnull().sum()
    total_nulls = null_in_each_col.sum()
    rows = df.shape[0]
    per_null = null_in_each_col.to_dict()
    for i in per_null:
        per_null[i] = round((per_null[i]/ rows)*100,2)

    total_cells = df.shape[0] * df.shape[1]
    total_per = round((total_nulls / total_cells) * 100,2)

    result = {"Missing Count": null_in_each_col.to_dict(),
               "Total Missing Count" : int(total_nulls),
               "Missing Percent" : per_null,
               "Total Missing Percent" : total_per}
    return result

