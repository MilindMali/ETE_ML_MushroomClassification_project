import os
from pathlib import Path

from src.logger import logger
from src.utils.common import get_size
import pandas as pd
from sklearn.model_selection import train_test_split

from src.entity.config_entity import DataIngestionConfig

class DataIngestion:
    def __init__(self, config: DataIngestionConfig):
        self.config = config

    def initiate_data_ingestion(self):

        df=pd.read_csv(self.config.data_path)

        # if "Unnamed: 0" in df.columns:
        #     df.drop(columns="Unnamed: 0",inplace=True)

        os.makedirs(os.path.dirname(self.config.root_dir),exist_ok=True)

        train_set, test_set=train_test_split(df, test_size=0.2, random_state=41)

        os.makedirs(os.path.dirname(self.config.train_data_path),exist_ok=True)
        os.makedirs(os.path.dirname(self.config.test_data_path),exist_ok=True)

        train_set.to_csv(self.config.train_data_path, index=False)
        test_set.to_csv(self.config.test_data_path, index=False)

        return (
            self.config.train_data_path,
            self.config.test_data_path
        )