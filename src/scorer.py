from src.duplicate_analysis import dup_analysis
from src.missing_analysis import missing_value_analysis
from src.outlier_analysis import outlier_analy

def score(df):
    dup = dup_analysis(df)["Duplicates Percent"]
    mis = missing_value_analysis(df)["Total Missing Percent"]
    out = outlier_analy(df)["Outlier Percent"]
    score = 100 - (dup + mis + out)
    if score >= 90 :
        grade = "A"
    elif score < 90 and score >= 80:
        grade = "B"
    elif score < 80 and score >= 70 :
        grade = "C"
    elif score < 70 and score >= 60 :
        grade = "D"
    else:
        grade = "F"

    return {"Score":float(score), "Grade": grade}