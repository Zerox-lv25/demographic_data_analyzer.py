import pandas as pd

def calculate_demographic_data(print_data=True):
    # Leer el dataset
    df = pd.read_csv("adult.data.csv")

    # 1. Número de personas por raza
    race_count = df['race'].value_counts()

    # 2. Edad promedio de los hombres
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. Porcentaje de personas con Bachelor's
    percentage_bachelors = round(
        (df['education'].value_counts()['Bachelors'] / len(df)) * 100, 1
    )

    # 4. Porcentaje con educación avanzada que ganan >50K
    higher_education = df[df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
    higher_education_rich = round(
        (len(higher_education[higher_education['salary'] == '>50K']) / len(higher_education)) * 100, 1
    )

    # 5. Porcentaje sin educación avanzada que ganan >50K
    lower_education = df[~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
    lower_education_rich = round(
        (len(lower_education[lower_education['salary'] == '>50K']) / len(lower_education)) * 100, 1
    )

    # 6. Mínimo de horas trabajadas por semana
    min_work_hours = df['hours-per-week'].min()

    # 7. Porcentaje de personas que trabajan el mínimo y ganan >50K
    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage = round(
        (len(num_min_workers[num_min_workers['salary'] == '>50K']) / len(num_min_workers)) * 100, 1
    )

    # 8. País con mayor porcentaje de >50K
    country_salary = df.groupby('native-country')['salary'].value_counts(normalize=True).unstack()
    country_salary['>50K'] = country_salary['>50K'] * 100
    highest_earning_country = country_salary['>50K'].idxmax()
    highest_earning_country_percentage = round(country_salary['>50K'].max(), 1)

    # 9. Ocupación más popular en India para >50K
    india_occupation = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = india_occupation['occupation'].value_counts().idxmax()

    # Diccionario de resultados
    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print("Min work time:", min_work_hours, "hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print("Highest percentage of rich people in country:", highest_earning_country_percentage)
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
