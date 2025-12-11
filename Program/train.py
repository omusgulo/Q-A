"""CLI trainer for the Q&A classifier.

Usage:
    python train.py --epochs 10

This script loads `dataset_qna.csv` (processed by `create_dataset.py`),
builds TF-IDF vectors using the vectorizer in `qa_model.QAModel`, trains an
`SGDClassifier` using `partial_fit` for the requested number of epochs, and
saves the trained classifier + label encoder to `qa_classifier.joblib`.

The script prints progress per epoch.
"""
import time
import argparse
import numpy as np
from joblib import dump

from qa_model import QAModel
from sklearn.linear_model import SGDClassifier
from sklearn.preprocessing import LabelEncoder


def main():
    p = argparse.ArgumentParser(description='Train Q&A classifier with epochs')
    p.add_argument('--csv', default='dataset_qna.csv', help='Path to dataset CSV')
    p.add_argument('--epochs', type=int, default=10, help='Number of epochs to train')
    p.add_argument('--out', default='qa_classifier.joblib', help='Output joblib file')
    p.add_argument('--seed', type=int, default=42, help='Random seed')
    args = p.parse_args()

    np.random.seed(args.seed)

    print('Loading dataset and model vectorizer...')
    m = QAModel(args.csv)
    X = m.vectorizer.transform(m.df['processed'].tolist())
    answers = m.df['jawaban'].astype(str).tolist()
    le = LabelEncoder().fit(answers)
    y = le.transform(answers)

    clf = SGDClassifier(loss='log_loss', max_iter=1, tol=None, random_state=args.seed)
    classes = np.unique(y)

    n = X.shape[0]
    start = time.time()
    print(f'Starting training: epochs={args.epochs}, samples={n}')
    for e in range(1, args.epochs + 1):
        perm = np.random.permutation(n)
        X_shuf = X[perm]
        y_shuf = y[perm]
        clf.partial_fit(X_shuf, y_shuf, classes=classes)
        print(f'  Epoch {e}/{args.epochs} completed')

    dump({'clf': clf, 'le': le}, args.out)
    elapsed = time.time() - start
    print(f'Training finished in {elapsed:.1f}s. Saved to {args.out}')


if __name__ == '__main__':
    main()
