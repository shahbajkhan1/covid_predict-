import sys
import os
import pickle
from sklearn.metrics import accuracy_score
from src.logger import get_logger
from src.exception import CustomException

logger = get_logger(__name__)

def save_object(file_path:str, obj:object):
    try:
        dir_path = os.path.dirname(file_path)
        os.makedirs(dir_path, exist_ok=True)

        with open(file_path, 'wb') as file_obj:
            pickle.dump(obj, file_obj)
            logger.info(f"Object saved successfully at {file_path}")

    except Exception as e:
        logger.error(f"Error occurred while saving object: {e}")
        raise CustomException(e, sys)

def load_object(file_path:str):
    try:
        with open(file_path, 'rb') as file_obj:
            obj = pickle.load(file_obj)
            logger.info(f"Object loaded successfully from {file_path}")
            return obj

    except Exception as e:
        logger.error(f"Error occurred while loading object: {e}")
        raise CustomException(e, sys)

def evaluate_model(x_train, y_train, x_test, y_test, model:dict):
    try:
        results = {}
        for model_name, model in model.items():
            model.fit(x_train, y_train)
            y_pred = model.predict(x_test)
            accuracy = accuracy_score(y_test, y_pred)
            results[model_name] = accuracy
            logger.info(f"Model {model_name} evaluation completed with accuracy: {accuracy}")
        return results

    except Exception as e:
        logger.error(f"Error occurred during model evaluation: {e}")
        raise CustomException(e, sys)