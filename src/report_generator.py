from src.profiler import profile_data
from src.missing_analysis import missing_value_analysis
from src.duplicate_analysis import dup_analysis
from src.outlier_analysis import outlier_analy
from src.scorer import score

def report(df, file_name):
    profile = profile_data(df)
    missing_value = missing_value_analysis(df)
    dup = dup_analysis(df)
    out = outlier_analy(df)
    s = score(df)
    columns_text = ""

    for col in profile["Column Names"]:
        columns_text += f"• {col}\n"
    missing_text = ""

    for col, count in missing_value["Missing Count"].items():

        if count > 0:

            missing_text += f"{col:<20} : {count}\n"

    d_type = ""
    for i in profile["Data Types"]:
        d_type += f"{i:<20} : {profile['Data Types'][i]} \n"


    rep = f"""
============================================================
                 DATA QUALITY REPORT
============================================================

Report Generated For : {file_name}

------------------------------------------------------------
1. DATASET OVERVIEW
------------------------------------------------------------

Rows                     : {profile["Rows"]}
Columns                  : {profile["Columns"]}

Column Names:
{columns_text}
------------------------------------------------------------
2. DATA TYPES
------------------------------------------------------------
{d_type}

------------------------------------------------------------
3. MISSING VALUE ANALYSIS
------------------------------------------------------------

Total Missing Values     : {missing_value["Total Missing Count"]}
Missing Percentage       : {missing_value["Total Missing Percent"]}

Column-wise Missing Values:

{missing_text}

------------------------------------------------------------
4. DUPLICATE ANALYSIS
------------------------------------------------------------

Duplicate Rows           : {dup["Duplicates Count"]}
Duplicate Percentage     : {dup["Duplicates Percent"]}

------------------------------------------------------------
5. OUTLIER ANALYSIS
------------------------------------------------------------

Outlier Column           : Salary
Outlier Count            : {out["Outlier Count"]}
Outlier Percentage       : {out["Outlier Percent"]}

Lower Bound              : {out["Lower Bound"]}
Upper Bound              : {out["Upper Bound"]}

------------------------------------------------------------
6. DATA QUALITY SCORE
------------------------------------------------------------

Quality Score            : {s["Score"]}
Grade                    : {s["Grade"]}

------------------------------------------------------------
7. EXECUTIVE SUMMARY
------------------------------------------------------------

The dataset contains {profile["Rows"]} records and {profile["Columns"]} columns.
A total of {missing_value["Total Missing Count"]} missing values, {dup["Duplicates Count"]} duplicate records,
and {out["Outlier Count"]} outliers were detected.

Overall Data Quality Score: {s["Score"]} (Grade {s["Grade"]})

============================================================
                  END OF REPORT
============================================================ """
    return rep

