import pandas as pd


def calculate_demographic_data(print_data=True):
    df = pd.read_csv("adult.data.csv")

    # 1. Number of people of each race
    race_count = df["race"].value_counts()

    # 2. Average age of men
    men = df[df["sex"] == "Male"]
    average_age_men = round(men["age"].mean(), 1)

    # 3. Percentage of people with a Bachelor's degree
    bachelors_people = df[df["education"] == "Bachelors"]
    percentage_bachelors = round((len(bachelors_people) / len(df)) * 100, 1)

    # 4. People with advanced education
    advanced_education = df[
        df["education"].isin(["Bachelors", "Masters", "Doctorate"])
    ]

    # Percentage of advanced-education people earning >50K
    higher_education_rich = round(
        (len(advanced_education[advanced_education["salary"] == ">50K"])
         / len(advanced_education)) * 100,
        1
    )

    # 5. People without advanced education
    lower_education = df[
        ~df["education"].isin(["Bachelors", "Masters", "Doctorate"])
    ]

    # Percentage of non-advanced-education people earning >50K
    lower_education_rich = round(
        (len(lower_education[lower_education["salary"] == ">50K"])
         / len(lower_education)) * 100,
        1
    )

    # 6. Minimum hours worked per week
    min_work_hours = df["hours-per-week"].min()

    # 7. Percentage earning >50K among people working minimum hours
    min_workers = df[df["hours-per-week"] == min_work_hours]

    rich_percentage = round(
        (len(min_workers[min_workers["salary"] == ">50K"])
         / len(min_workers)) * 100,
        1
    )

    # 8. Country with the highest percentage of people earning >50K
    country_total = df["native-country"].value_counts()

    rich_people = df[df["salary"] == ">50K"]
    country_rich = rich_people["native-country"].value_counts()

    country_percentage = (country_rich / country_total) * 100

    highest_earning_country = country_percentage.idxmax()
    highest_earning_country_percentage = round(country_percentage.max(), 1)

    # 9. Most popular occupation in India among people earning >50K
    rich_people_india = df[
        (df["native-country"] == "India") &
        (df["salary"] == ">50K")
    ]

    top_IN_occupation = rich_people_india["occupation"].value_counts().idxmax()

    # Print answers when running main.py
    if print_data:
        print("Number of each race:")
        print(race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:", percentage_bachelors)
        print("Percentage with higher education that earn >50K:", higher_education_rich)
        print("Percentage without higher education that earn >50K:", lower_education_rich)
        print("Min work time:", min_work_hours, "hours/week")
        print("Percentage of rich among those who work fewest hours:", rich_percentage)
        print("Country with highest percentage of rich:", highest_earning_country)
        print("Highest percentage of rich people in country:", highest_earning_country_percentage)
        print("Top occupations in India:", top_IN_occupation)

    # Return all answers
    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation
    }
