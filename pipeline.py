import os
import pandas as pd
import matplotlib.pyplot as plt


class DataPipeline:
    def __init__(self, filepath):
        self.filepath = filepath
        self.df = pd.read_csv(filepath)
        self.cleaned_df = None

    def clean(self):
        df = self.df.copy()

        duplicates_removed = 0
        missing_fixed = 0
        invalid_fixed = 0


        # Remove duplicates
        before = len(df)
        df = df.drop_duplicates(subset="employee_id", keep="first")
        duplicates_removed = before - len(df)

      
        # Standardize text columns
        text_cols = ["name", "department", "office_location"]
        for col in text_cols:
            if col in df.columns:
                df[col] = df[col].astype(str).str.strip().str.title()


        # Normalize department names
        dept_map = {
            "Hr": "HR",
            "H.R.": "HR",
            "Human Resources": "HR",
            "Finance ": "Finance",
            "Fin": "Finance",
            "Engineering ": "Engineering",
            "Eng": "Engineering",
            "Sales ": "Sales",
            "Sale": "Sales",
            "Marketing ": "Marketing",
            "Mktg": "Marketing"
        }

        df["department"] = df["department"].replace(dept_map)

        
        # Normalize office locations
        location_map = {
            "Ny": "New York",
            "New York City": "New York",
            "Nyc": "New York",
            "Atx": "Austin",
            "Austin, Tx": "Austin",
            "Seattle": "Seattle",
            "Sea": "Seattle",
            "Chicago": "Chicago",
            "Chi": "Chicago",
            "Work From Home": "Remote",
            "Remote": "Remote"
        }

        df["office_location"] = df["office_location"].replace(location_map)


        # Convert salary
        df["salary"] = (
            df["salary"]
            .astype(str)
            .str.replace("$", "", regex=False)
            .str.replace(",", "", regex=False)
        )

        df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

       
        # Convert survey_data
        df["survey_date"] = pd.to_datetime(
            df["survey_date"],
            errors="coerce"
        )

       
        # Handle missing values
        for col in ["salary", "years_experience", "satisfaction_score", ]:
            if col in df.columns:
                missing = df[col].isna().sum()
                missing_fixed += missing
                df[col] = df[col].fillna(df[col].median())

        for col in ["department", "office_location"]:
            if col in df.columns:
                missing = df[col].isna().sum()
                missing_fixed += missing
                df[col] = df[col].fillna("Unknown")

        
        # Fix invalid values
        invalid_salary = (df["salary"] < 0).sum()
        invalid_fixed += invalid_salary
        df.loc[df["salary"] < 0, "salary"] = df["salary"].median()

        invalid_exp = (df["years_experience"] > 50).sum()
        invalid_fixed += invalid_exp
        df.loc[df["years_experience"] > 50, "years_experience"] = df["years_experience"].median()

        invalid_sat = ((df["satisfaction_score"] < 1) | (df["satisfaction_score"] > 10)).sum()
        invalid_fixed += invalid_sat
        df.loc[
            (df["satisfaction_score"] < 1) | (df["satisfaction_score"] > 10),
            "satisfaction_score"
        ] = df["satisfaction_score"].median()

        self.cleaned_df = df

        print(f"Removed {duplicates_removed} duplicates")
        print(f"Fixed {missing_fixed} missing values")
        print(f"Fixed {invalid_fixed} invalid values")

    def analyze(self):
        df = self.cleaned_df

        print("\n--- ANALYSIS SUMMARY ---\n")

        avg_salary = df.groupby("department")["salary"].mean()
        print("Average Salary by Department:")
        print("$" + avg_salary.round(2).astype(str))
        print()

        avg_satisfaction = df.groupby("department")["satisfaction_score"].mean()
        print("Average Satisfaction by Department:")
        print(avg_satisfaction.round(2).astype(str))
        print()

        headcount = df["office_location"].value_counts()
        print("Headcount by Office:")
        print(headcount)
        print()

        corr = df["years_experience"].corr(df["salary"])
        print(f"Correlation: Experience vs Salary = {corr:.2f}")
        print()

        # Additional insight: Average salary by office location
        avg_salary_location = df.groupby("office_location")["salary"].mean()
        print("Average Salary by Office Location:")
        print("$" + avg_salary_location.round(2).astype(str))
        print()

    def visualize(self, output_path="output/charts.png"):
        df = self.cleaned_df

        os.makedirs("output", exist_ok=True)

        plt.figure(figsize=(12, 8))

        # Chart 1
        plt.subplot(2, 1, 1)
        avg_salary = df.groupby("department")["salary"].mean()
        avg_salary.plot(kind="bar")
        plt.title("Average Salary by Department")
        plt.ylabel("Salary")
        plt.xlabel("Department")
        plt.xticks(rotation=45)


        # Chart 2
        plt.subplot(2, 1, 2)
        df["salary"].plot(kind="hist", bins=20)
        plt.title("Salary Distribution")
        plt.xlabel("Salary")
        plt.ylabel("Frequency")
        

        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()

        print(f"Charts saved to {output_path}")

    def export(self, output_path="output/clean_data.csv"):
        os.makedirs("output", exist_ok=True)
        self.cleaned_df.to_csv(output_path, index=False)
        print(f"Cleaned data saved to {output_path}")

    def run(self):
        self.clean()
        self.analyze()
        self.visualize()
        self.export()
