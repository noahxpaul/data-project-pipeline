# Simple Data Pipeline for Employee Survey Data

from pipeline import DataPipeline

if __name__ == "__main__":
    pipeline = DataPipeline("data/messy_employee_survey.csv")
    pipeline.run()
