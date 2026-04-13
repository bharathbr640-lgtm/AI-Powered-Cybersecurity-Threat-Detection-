"""
Utility helpers for AI-Cybersecurity-Threat-Detection project.

Includes:
- safe directory creation
- simple logging helper
- save/load model (joblib)
- save predictions to CSV
- plotting helpers (confusion matrix, distribution)
"""

import os
import joblib
import logging
from typing import Any
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix

# ---------------------------
# Basic logging configuration
# ---------------------------
def get_logger(name: str = "ai-cybersec", level=logging.INFO) -> logging.Logger:
    """
    Returns a logger configured to print messages to console.
    Use `logger.info(...)`, `logger.error(...)`, etc.
    """
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(level)
        ch = logging.StreamHandler()
        ch.setLevel(level)
        formatter = logging.Formatter("[%(asctime)s] %(levelname)s: %(message)s",
                                      datefmt="%Y-%m-%d %H:%M:%S")
        ch.setFormatter(formatter)
        logger.addHandler(ch)
    return logger


# ---------------------------
# Directory helpers
# ---------------------------
def ensure_dir(path: str) -> None:
    """Create directory if it doesn't exist."""
    os.makedirs(path, exist_ok=True)


# ---------------------------
# Model persistence
# ---------------------------
def save_model(model: Any, path: str) -> None:
    """
    Save model to disk using joblib.
    Example: save_model(model, 'models/model.pkl')
    """
    ensure_dir(os.path.dirname(path) or ".")
    joblib.dump(model, path)


def load_model(path: str) -> Any:
    """
    Load model from disk.
    Example: model = load_model('models/model.pkl')
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"Model file not found: {path}")
    return joblib.load(path)


# ---------------------------
# Predictions / outputs
# ---------------------------
def save_predictions(df: pd.DataFrame, path: str) -> None:
    """
    Save predictions dataframe to CSV.
    Example df columns: ['Index', 'Actual', 'Predicted', 'Status']
    """
    ensure_dir(os.path.dirname(path) or ".")
    df.to_csv(path, index=False)


# ---------------------------
# Plotting helpers
# ---------------------------
def plot_confusion_matrix(y_true, y_pred, labels=None, save_path: str = None, show: bool = False):
    """
    Plot and optionally save confusion matrix heatmap.
    Args:
        y_true: true labels
        y_pred: predicted labels
        labels: list of label names (e.g., ['Normal', 'Attack'])
        save_path: path to save image (e.g., 'images/confusion_matrix.png')
        show: whether to call plt.show()
    """
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=labels, yticklabels=labels)
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.title("Confusion Matrix")
    if save_path:
        ensure_dir(os.path.dirname(save_path) or ".")
        plt.savefig(save_path, bbox_inches="tight")
    if show:
        plt.show()
    plt.close()


def plot_label_distribution(y, labels=None, save_path: str = None, show: bool = False):
    """
    Plot bar chart of label distribution.
    Args:
        y: 1D array-like of labels
        labels: label names mapping (optional)
        save_path: where to save the plot
        show: whether to plt.show()
    """
    series = pd.Series(y)
    counts = series.value_counts().sort_index()
    plt.figure(figsize=(6, 4))
    ax = counts.plot(kind="bar")
    if labels:
        ax.set_xticklabels([labels[i] for i in counts.index], rotation=0)
    plt.title("Label Distribution")
    plt.xlabel("Label")
    plt.ylabel("Count")
    if save_path:
        ensure_dir(os.path.dirname(save_path) or ".")
        plt.savefig(save_path, bbox_inches="tight")
    if show:
        plt.show()
    plt.close()


# ---------------------------
# Small helper to format alerts
# ---------------------------
def format_alert(index: int, feature_dict: dict, reason: str) -> str:
    """
    Nicely format an alert string for console output or logs.
    feature_dict: e.g. {'duration': 1, 'src_bytes': 15000, 'dst_bytes': 0}
    """
    parts = [f"Index: {index}"]
    for k, v in feature_dict.items():
        parts.append(f"{k}: {v}")
    parts.append(f"Reason: {reason}")
    return " | ".join(parts)