from src.pipeline.predict_pipeline import (
    PredictPipeline,
    CustomData
)

data = CustomData(
    gender="female",
    race_ethnicity="group B",
    parental_level_of_education="bachelor's degree",
    lunch="standard",
    test_preparation_course="none",
    reading_score=72,
    writing_score=74
)

pred_df = data.get_data_as_dataframe()

print(pred_df)

predict_pipeline = PredictPipeline()

result = predict_pipeline.predict(
    pred_df
)

print(
    f"Predicted Math Score: {result[0]}"
)