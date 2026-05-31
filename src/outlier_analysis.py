def outlier_analy(df):
    salary = df["Salary"]
    q1 = salary.quantile(0.25)
    q3 = salary.quantile(0.75)
    iqr = q3 - q1
    l_bound = q1 - 1.5*(iqr)
    u_bound = q3 + 1.5*(iqr)
    outliers = salary[(salary < l_bound) | (salary > u_bound)]
    outlier_count = len(outliers)
    return {"Q1":int(q1),
            "Q3":int(q3),
             "IQR":int(iqr),
              "Lower Bound":int(l_bound),
               "Upper Bound": int(u_bound),
                 "Outlier Count": outlier_count,
                 "Outlier Percent": round((outlier_count/len(salary))*100,2)}