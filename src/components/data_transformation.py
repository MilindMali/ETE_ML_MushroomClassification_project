import os
from src.logger import logger
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
import pandas as pd
from src.entity.config_entity import DataTransformationConfig


class DataTransformation:
    def __init__(self, config: DataTransformationConfig):
        self.config = config

    ## Note: You can add different data transformation techniques such as Scaler, PCA and all
    #You can perform all kinds of EDA in ML cycle here before passing this data to the model

    # I am only adding train_test_spliting cz this data is already cleaned up
    def label_encoding_to_all_feature(self):
        #transforming train data 
        train_data = pd.read_csv(self.config.train_data_path)
        
        # converting all categorical columns to numerical
        logger.info("Data Transformatino: converting all categorical columns to numerical using LabelEncoder")

        labelencoder=LabelEncoder()
        for column in train_data.columns:
            train_data[column] = labelencoder.fit_transform(train_data[column])
        logger.info("Columns datatype after converting to numerical")
        logger.info(f"{train_data.dtypes}")
        train_data.to_csv(os.path.join(self.config.root_dir, "train.csv"),index=False)

        #transforming test data
        test_data = pd.read_csv(self.config.test_data_path)        
            # converting all categorical columns to numerical

        if "Unnamed: 0" in test_data.columns:
            test_data.drop(columns="Unnamed: 0",inplace=True)

        logger.info("Data Transformatino: converting all categorical columns to numerical using LabelEncoder")

        labelencoder=LabelEncoder()
        for column in test_data.columns:
            test_data[column] = labelencoder.fit_transform(test_data[column])
        logger.info("Columns datatype after converting to numerical")
        logger.info(f"{test_data.dtypes}")
        test_data.to_csv(os.path.join(self.config.root_dir, "test.csv"),index=False)



    # def train_test_spliting(self):
    #     data = pd.read_csv(self.config.root_dir+"/data.csv")

    #     # Split the data into training and test sets. (0.75, 0.25) split.
    #     train, test = train_test_split(data,random_state=42,test_size=.2)

    #     train.to_csv(os.path.join(self.config.root_dir, "train.csv"),index = False)
    #     test.to_csv(os.path.join(self.config.root_dir, "test.csv"),index = False)

    #     logger.info("Splited data into training and test sets")
    #     logger.info(train.shape)
    #     logger.info(test.shape)

    #     print(train.shape)
        # print(test.shape)
        