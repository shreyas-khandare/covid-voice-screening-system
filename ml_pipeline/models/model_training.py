"""
Model Training Module for COVID Voice Detection

This module handles:
- Loading extracted features
- Data splitting (train/validation/test)
- Model training (SVC, Random Forest)
- Hyperparameter optimization
- Model evaluation
- Model saving
"""

import os
import numpy as np
import pandas as pd
from pathlib import Path
import logging
import joblib
import json
from datetime import datetime

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score
)
from sklearn.pipeline import Pipeline

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("model_training.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class ModelTrainer:
    """Class for training and evaluating COVID voice detection models."""
    
    def __init__(self, 
                 features_path, 
                 models_dir,
                 random_state=42,
                 test_size=0.2,
                 val_size=0.2):
        """
        Initialize the ModelTrainer.
        
        Args:
            features_path (str): Path to the CSV file with extracted features
            models_dir (str): Directory to save trained models
            random_state (int): Random seed for reproducibility
            test_size (float): Proportion of data to use for testing
            val_size (float): Proportion of training data to use for validation
        """
        self.features_path = Path(features_path)
        self.models_dir = Path(models_dir)
        self.random_state = random_state
        self.test_size = test_size
        self.val_size = val_size
        
        # Create models directory if it doesn't exist
        os.makedirs(self.models_dir, exist_ok=True)
        
        # Initialize metrics storage
        self.metrics = {}
        
    def load_data(self):
        """
        Load the features data and prepare for training.
        
        Returns:
            tuple: X (features), y (labels), feature_names
        """
        # Load the features
        df = pd.read_csv(self.features_path)
        
        # Separate features and labels
        feature_cols = [col for col in df.columns if col not in ['file_id', 'label']]
        X = df[feature_cols].values
        y = df['label'].values
        
        logger.info(f"Loaded {len(df)} samples with {len(feature_cols)} features")
        logger.info(f"Class distribution: {np.bincount(y)}")
        
        return X, y, feature_cols
    
    def split_data(self, X, y):
        """
        Split data into train, validation, and test sets.
        
        Args:
            X (numpy.ndarray): Features
            y (numpy.ndarray): Labels
            
        Returns:
            tuple: X_train, X_val, X_test, y_train, y_val, y_test
        """
        # First split: separate test set
        X_train_val, X_test, y_train_val, y_test = train_test_split(
            X, y, test_size=self.test_size, random_state=self.random_state, stratify=y
        )
        
        # Second split: separate validation set from training set
        val_ratio = self.val_size / (1 - self.test_size)
        X_train, X_val, y_train, y_val = train_test_split(
            X_train_val, y_train_val, test_size=val_ratio, 
            random_state=self.random_state, stratify=y_train_val
        )
        
        logger.info(f"Train set: {X_train.shape[0]} samples")
        logger.info(f"Validation set: {X_val.shape[0]} samples")
        logger.info(f"Test set: {X_test.shape[0]} samples")
        
        return X_train, X_val, X_test, y_train, y_val, y_test
    
    def train_svc_model(self, X_train, y_train, X_val, y_val):
        """
        Train an SVC model with hyperparameter optimization.
        
        Args:
            X_train (numpy.ndarray): Training features
            y_train (numpy.ndarray): Training labels
            X_val (numpy.ndarray): Validation features
            y_val (numpy.ndarray): Validation labels
            
        Returns:
            sklearn.pipeline.Pipeline: Trained SVC pipeline
        """
        logger.info("Training SVC model...")
        
        # Create pipeline with preprocessing and model
        pipeline = Pipeline([
            ('scaler', StandardScaler()),
            ('svc', SVC(random_state=self.random_state))
        ])
        
        # Define hyperparameter grid
        param_grid = {
            'svc__C': [0.1, 1, 10, 100],
            'svc__gamma': ['scale', 'auto', 0.1, 0.01],
            'svc__kernel': ['rbf', 'linear', 'poly']
        }
        
        # Perform grid search
        grid_search = GridSearchCV(
            pipeline, param_grid, cv=5, scoring='f1', n_jobs=-1, verbose=1
        )
        grid_search.fit(X_train, y_train)
        
        # Get best model
        best_model = grid_search.best_estimator_
        
        # Evaluate on validation set
        y_val_pred = best_model.predict(X_val)
        val_accuracy = accuracy_score(y_val, y_val_pred)
        val_f1 = f1_score(y_val, y_val_pred)
        
        logger.info(f"Best SVC parameters: {grid_search.best_params_}")
        logger.info(f"Validation accuracy: {val_accuracy:.4f}")
        logger.info(f"Validation F1 score: {val_f1:.4f}")
        
        # Store metrics
        self.metrics['svc'] = {
            'best_params': grid_search.best_params_,
            'validation_accuracy': val_accuracy,
            'validation_f1': val_f1
        }
        
        return best_model
    
    def train_random_forest_model(self, X_train, y_train, X_val, y_val):
        """
        Train a Random Forest model with hyperparameter optimization.
        
        Args:
            X_train (numpy.ndarray): Training features
            y_train (numpy.ndarray): Training labels
            X_val (numpy.ndarray): Validation features
            y_val (numpy.ndarray): Validation labels
            
        Returns:
            sklearn.pipeline.Pipeline: Trained Random Forest pipeline
        """
        logger.info("Training Random Forest model...")
        
        # Create pipeline with preprocessing and model
        pipeline = Pipeline([
            ('scaler', StandardScaler()),
            ('rf', RandomForestClassifier(random_state=self.random_state))
        ])
        
        # Define hyperparameter grid
        param_grid = {
            'rf__n_estimators': [100, 200, 300],
            'rf__max_depth': [None, 10, 20, 30],
            'rf__min_samples_split': [2, 5, 10],
            'rf__min_samples_leaf': [1, 2, 4]
        }
        
        # Perform grid search
        grid_search = GridSearchCV(
            pipeline, param_grid, cv=5, scoring='f1', n_jobs=-1, verbose=1
        )
        grid_search.fit(X_train, y_train)
        
        # Get best model
        best_model = grid_search.best_estimator_
        
        # Evaluate on validation set
        y_val_pred = best_model.predict(X_val)
        val_accuracy = accuracy_score(y_val, y_val_pred)
        val_f1 = f1_score(y_val, y_val_pred)
        
        logger.info(f"Best Random Forest parameters: {grid_search.best_params_}")
        logger.info(f"Validation accuracy: {val_accuracy:.4f}")
        logger.info(f"Validation F1 score: {val_f1:.4f}")
        
        # Store metrics
        self.metrics['random_forest'] = {
            'best_params': grid_search.best_params_,
            'validation_accuracy': val_accuracy,
            'validation_f1': val_f1
        }
        
        return best_model
    
    def evaluate_model(self, model, X_test, y_test, model_name):
        """
        Evaluate a model on the test set.
        
        Args:
            model (sklearn.pipeline.Pipeline): Trained model
            X_test (numpy.ndarray): Test features
            y_test (numpy.ndarray): Test labels
            model_name (str): Name of the model
            
        Returns:
            dict: Evaluation metrics
        """
        logger.info(f"Evaluating {model_name} on test set...")
        
        # Make predictions
        y_pred = model.predict(X_test)
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        
        # Calculate ROC AUC if the model provides probability estimates
        try:
            y_prob = model.predict_proba(X_test)[:, 1]
            auc = roc_auc_score(y_test, y_prob)
        except:
            auc = None
        
        # Calculate confusion matrix
        cm = confusion_matrix(y_test, y_pred)
        
        # Print classification report
        report = classification_report(y_test, y_pred)
        logger.info(f"Classification Report for {model_name}:\n{report}")
        
        # Store test metrics
        test_metrics = {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'roc_auc': auc,
            'confusion_matrix': cm.tolist()
        }
        
        self.metrics[model_name]['test'] = test_metrics
        
        logger.info(f"Test accuracy: {accuracy:.4f}")
        logger.info(f"Test F1 score: {f1:.4f}")
        
        return test_metrics
    
    def save_model(self, model, model_name, feature_names):
        """
        Save a trained model and its metadata.
        
        Args:
            model (sklearn.pipeline.Pipeline): Trained model
            model_name (str): Name of the model
            feature_names (list): Names of the features
            
        Returns:
            str: Path to the saved model
        """
        # Create timestamp for versioning
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        model_dir = self.models_dir / f"{model_name}_v1.0_{timestamp}"
        os.makedirs(model_dir, exist_ok=True)
        
        # Save model
        model_path = model_dir / f"{model_name}_model.joblib"
        joblib.dump(model, model_path)
        
        # Save feature names
        with open(model_dir / "feature_names.json", "w") as f:
            json.dump(feature_names, f)
        
        # Save metrics
        with open(model_dir / "metrics.json", "w") as f:
            # Convert numpy types to native Python types for JSON serialization
            metrics_json = {}
            for k, v in self.metrics[model_name].items():
                if isinstance(v, dict):
                    metrics_json[k] = {}
                    for kk, vv in v.items():
                        if isinstance(vv, np.ndarray):
                            metrics_json[k][kk] = vv.tolist()
                        else:
                            metrics_json[k][kk] = vv
                else:
                    metrics_json[k] = v
            
            json.dump(metrics_json, f, indent=4)
        
        logger.info(f"Model saved to {model_path}")
        
        return model_path
    
    def train_and_evaluate(self):
        """
        Run the complete training and evaluation pipeline.
        
        Returns:
            tuple: (best_model, best_model_path, best_model_name)
        """
        # Load data
        X, y, feature_names = self.load_data()
        
        # Split data
        X_train, X_val, X_test, y_train, y_val, y_test = self.split_data(X, y)
        
        # Train models
        svc_model = self.train_svc_model(X_train, y_train, X_val, y_val)
        rf_model = self.train_random_forest_model(X_train, y_train, X_val, y_val)
        
        # Evaluate models on test set
        svc_metrics = self.evaluate_model(svc_model, X_test, y_test, 'svc')
        rf_metrics = self.evaluate_model(rf_model, X_test, y_test, 'random_forest')
        
        # Select best model based on test F1 score
        if svc_metrics['f1_score'] > rf_metrics['f1_score']:
            best_model = svc_model
            best_model_name = 'svc'
            logger.info("SVC model selected as best model")
        else:
            best_model = rf_model
            best_model_name = 'random_forest'
            logger.info("Random Forest model selected as best model")
        
        # Save best model
        best_model_path = self.save_model(best_model, best_model_name, feature_names)
        
        return best_model, best_model_path, best_model_name


if __name__ == "__main__":
    # Define paths
    features_path = Path("../features/extracted_features.csv")
    models_dir = Path("../models")
    
    # Create model trainer
    trainer = ModelTrainer(
        features_path=features_path,
        models_dir=models_dir,
        random_state=42,
        test_size=0.2,
        val_size=0.2
    )
    
    # Train and evaluate models
    best_model, best_model_path, best_model_name = trainer.train_and_evaluate()
    
    logger.info(f"Best model: {best_model_name}")
    logger.info(f"Best model path: {best_model_path}")
