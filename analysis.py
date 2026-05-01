from sklearn.metrics import precision_score, recall_score, f1_score, confusion_matrix
import pandas as pd


# Evaluate model predictions
def evaluate_model(y_true, y_pred):

    precision = precision_score(
        y_true,
        y_pred,
        average="weighted",
        zero_division=0
    )

    recall = recall_score(
        y_true,
        y_pred,
        average="weighted",
        zero_division=0
    )

    f1 = f1_score(
        y_true,
        y_pred,
        average="weighted",
        zero_division=0
    )

    cm = confusion_matrix(y_true, y_pred)

    return {
        "Precision": round(precision * 100, 2),
        "Recall": round(recall * 100, 2),
        "F1 Score": round(f1 * 100, 2),
        "Confusion Matrix": cm
    }


# Convert confusion matrix into table
def confusion_matrix_to_dataframe(cm, class_names):

    return pd.DataFrame(
        cm,
        index=[f"Actual_{name}" for name in class_names],
        columns=[f"Predicted_{name}" for name in class_names]
    )
