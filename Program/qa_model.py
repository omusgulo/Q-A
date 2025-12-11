"""Q&A model with TF-IDF retrieval and optional supervised classifier trained with epochs.

Features:
- TF-IDF + cosine similarity retrieval
- Optional SGDClassifier (log loss) trained using partial_fit over multiple epochs (user-controlled)
- Returns answer text + similarity score + descriptive text + source link

Usage:
    m = QAModel('dataset_qna.csv')
    # to train classifier with epochs (optional):
    m.train_classifier(epochs=5)
    ans, score, desc, link = m.answer('Apa visi prodi?')
"""
import os
import pandas as pd
import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.linear_model import SGDClassifier
from sklearn.preprocessing import LabelEncoder
from joblib import dump, load


def _softmax(x):
    e_x = np.exp(x - np.max(x))
    return e_x / e_x.sum(axis=-1, keepdims=True)


class QAModel:
    def __init__(self, csv_path='dataset_qna.csv'):
        """Initialize model from CSV. CSV should have columns: pertanyaan, jawaban, deskripsi, link"""
        self.csv_path = csv_path
        self.df = pd.read_csv(csv_path)
        self.stopwords = set(self._load_stopwords())
        # preprocess dataset questions and build vectorizer
        self.df['processed'] = self.df['pertanyaan'].astype(str).apply(self._preprocess)
        self.vectorizer = TfidfVectorizer()
        self.doc_vectors = self.vectorizer.fit_transform(self.df['processed'].tolist())

        # classifier artifacts
        self.classifier = None
        self.le = None
        # try to load existing classifier if saved
        if os.path.exists('qa_classifier.joblib'):
            try:
                obj = load('qa_classifier.joblib')
                self.classifier = obj.get('clf')
                self.le = obj.get('le')
            except Exception:
                self.classifier = None
                self.le = None

    def _load_stopwords(self):
        sw = [
            'yang','di','ke','dari','dan','atau','pada','untuk','dengan','sebagai',
            'adalah','ini','itu','oleh','karena','juga','apa','bagaimana','berapa'
        ]
        return sw

    def _tokenize(self, text):
        text = text.lower()
        text = re.sub(r'[^a-z0-9\s]', ' ', text)
        tokens = [t for t in text.split() if t and t not in self.stopwords]
        return tokens

    def _preprocess(self, text):
        tokens = self._tokenize(str(text))
        return ' '.join(tokens)

    def train_classifier(self, epochs=5):
        """Train an SGDClassifier using partial_fit across `epochs`.

        The classifier treats each unique answer text as a class label.
        The trained classifier is saved to `qa_classifier.joblib`.
        """
        X = self.vectorizer.transform(self.df['processed'].tolist())
        answers = self.df['jawaban'].astype(str).tolist()
        self.le = LabelEncoder().fit(answers)
        y = self.le.transform(answers)

        clf = SGDClassifier(loss='log', max_iter=1, tol=None, random_state=42)
        classes = np.unique(y)
        n = X.shape[0]
        for e in range(epochs):
            # shuffle data each epoch to reduce ordering bias
            perm = np.random.permutation(n)
            X_shuf = X[perm]
            y_shuf = y[perm]
            # for large datasets, consider minibatch partial_fit
            clf.partial_fit(X_shuf, y_shuf, classes=classes)

        # save classifier and label encoder
        dump({'clf': clf, 'le': self.le}, 'qa_classifier.joblib')
        self.classifier = clf
        return True

    def answer(self, question):
        """Return (answer_text, similarity_score, description, link)

        The method prefers a high-confidence classifier prediction (if available).
        Otherwise it falls back to TF-IDF retrieval.
        """
        qproc = self._preprocess(question)
        qv = self.vectorizer.transform([qproc])
        sims = cosine_similarity(qv, self.doc_vectors)[0]
        idx = int(np.argmax(sims))
        best_score = float(sims[idx])
        answer_text = str(self.df.iloc[idx]['jawaban'])
        description = str(self.df.iloc[idx].get('deskripsi', '')) if 'deskripsi' in self.df.columns else ''
        link = str(self.df.iloc[idx].get('link', '')) if 'link' in self.df.columns else ''

        # if classifier exists, check its confidence and update the answer variables
        if self.classifier is not None and self.le is not None:
            try:
                dec = self.classifier.decision_function(qv)
                # decision_function may return 1d for binary or 2d for multiclass
                if isinstance(dec, np.ndarray):
                    if dec.ndim == 1:
                        probs = _softmax(dec)
                        top_idx = int(np.argmax(probs))
                        top_conf = float(np.max(probs))
                    else:
                        probs = _softmax(dec[0])
                        top_idx = int(np.argmax(probs))
                        top_conf = float(np.max(probs))
                    # map class index back to label
                    try:
                        pred_label = self.le.inverse_transform([top_idx])[0]
                    except Exception:
                        pred_label = None
                    if top_conf >= 0.60 and pred_label is not None:
                        # find the first row matching the predicted answer to get desc/link
                        rows = self.df[self.df['jawaban'] == pred_label]
                        if not rows.empty:
                            idx2 = rows.index[0]
                            answer_text = pred_label
                            description = str(self.df.loc[idx2].get('deskripsi', description))
                            link = str(self.df.loc[idx2].get('link', link))
                            best_score = float(top_conf)
            except Exception:
                # fallback to TF-IDF retrieval (keep previously computed best_score)
                pass

        # always return a consistent 4-tuple
        return answer_text, best_score, description, link


if __name__ == '__main__':
    m = QAModel('dataset_qna.csv')
    print('QA Model loaded. Type "exit" to quit.\n')
    while True:
        q = input('Tanya: ')
        if q.strip().lower() in ('exit', 'quit'):
            break
        ans, score, desc, link = m.answer(q)
        if score < 0.3:
            print('Tidak ditemukan jawaban (score={:.3f})\n'.format(score))
        else:
            print('Jawaban (score={:.3f}):\n{}\n'.format(score, ans))
            if desc:
                print('\nDeskripsi:')
                print(desc)
            if link:
                print('\nSumber: {}'.format(link))
