import os
import sys
import numpy as np
from src.logger import get_logger
from src.exception import CustomException
from dataclasses import dataclass
from sklearn.preprocessing import OneHotEncoder , OrdinalEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
import pandas as pd
from src.utils import save_object

logger = get_logger(__name__)

@dataclass
class DataTransformationconfig:
    preprocessor_obj_file_path = os.path.join('artifacts', 'preprocessor.pkl')

class DataTransformation:
    
    def __init__(self):
        self.data_transformation_config = DataTransformationconfig()

    def get_data_transformer_object(self):
        try:
            numerical_columns = ['age', 'fever']
            ordinal_columns = ['cough']
            onehot_columns = ['gender','city']

            num_pipeline = Pipeline(
                steps=[
                    ('imputer', SimpleImputer(strategy='mean')),
                ]
            )

            ordinal_pipeline = Pipeline(
                steps=[ 
                    
                  ('ordinal_encoder', OrdinalEncoder(categories=[['Mild','Strong']])),
                ]
            )

            onehot_pipeline = Pipeline(
                steps=[
                    ('onehot_encoder', OneHotEncoder(
                        handle_unknown='ignore',
                        sparse_output=False
                    )),
                ]
            )
            preprocessor = ColumnTransformer(
                transformers=[
                    ('num_pipeline', num_pipeline, numerical_columns),
                    ('ordinal_pipeline', ordinal_pipeline, ordinal_columns),
                    ('onehot_pipeline', onehot_pipeline, onehot_columns)
                ]
            )
            logger.info("Data transformation object created successfully.")
            return preprocessor
        except Exception as e:
            logger.error("Error in get_data_transformer_object: %s", str(e))
            raise CustomException(e, sys)

    def initiate_data_transformation(self, train_path, test_path):
        try:
            train_df = pd.read_csv(train_path)
            test_df = pd.read_csv(test_path)

            logger.info("Read train and test data completed.")

            preprocessor_obj = self.get_data_transformer_object()

            target_column_name = 'has_covid'
            drop_columns = [target_column_name]

            input_feature_train_df = train_df.drop(columns=drop_columns, axis=1)
            target_feature_train_df = train_df[target_column_name].map({'Yes': 1, 'No': 0})

            input_feature_test_df = test_df.drop(columns=drop_columns, axis=1)
            target_feature_test_df = test_df[target_column_name].map({'Yes': 1, 'No': 0})

            logger.info("Applying preprocessing object on training and testing datasets.")

            input_feature_train_arr = preprocessor_obj.fit_transform(input_feature_train_df)
            input_feature_test_arr = preprocessor_obj.transform(input_feature_test_df)

            train_arr = np.c_[input_feature_train_arr, np.array(target_feature_train_df)]
            test_arr = np.c_[input_feature_test_arr, np.array(target_feature_test_df)]

            save_object(
                file_path=self.data_transformation_config.preprocessor_obj_file_path,
                obj=preprocessor_obj
            )

            logger.info("Preprocessor object saved successfully.")

            return (
                train_arr,
                test_arr,
                self.data_transformation_config.preprocessor_obj_file_path
            )
        except Exception as e:
            logger.error("Error in initiate_data_transformation: %s", str(e))
            raise CustomException(e, sys)    


if __name__ == "__main__":
    data_transformation = DataTransformation()
    train_path = "artifacts/train.csv"
    test_path = "artifacts/test.csv"
    data_transformation.initiate_data_transformation(train_path, test_path)
