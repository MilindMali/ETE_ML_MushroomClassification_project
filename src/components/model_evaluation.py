import os
from pathlib import Path
from src.logger import logger
from sklearn.metrics import accuracy_score,confusion_matrix
from urllib.parse import urlparse 
import mlflow
import mlflow.sklearn
import numpy as np
import pandas as pd
import joblib
from src.entity.config_entity    import ModelEvaluationConfig
from src.utils.common import save_json
class ModelEvaluation:
    def __init__(self, config: ModelEvaluationConfig):
        self.config = config
    
    def eval_metrics(self,actual, pred):
        acc = accuracy_score(actual,pred)
        logger.info(f"model accuracy_score is :{acc}")
        mat = confusion_matrix(actual,pred)
        logger.info(f"model confusion matrix is :{mat}")


        return acc

    def prediction_on_test_data(self):
        logger.info("Prediction for test data")
        test_data = pd.read_csv(self.config.test_data_path)
        model = joblib.load(self.config.model_path)
        test_x = test_data.drop([self.config.target_column], axis=1)
        test_y = test_data[[self.config.target_column]]
        predicted_qualities = model.predict(test_x)        
        acc = self.eval_metrics(test_y, predicted_qualities)
        
        # Saving metrics as local
        scores = {"accuracy": acc}
        save_json(path=Path(self.config.metric_file_name), data=scores)