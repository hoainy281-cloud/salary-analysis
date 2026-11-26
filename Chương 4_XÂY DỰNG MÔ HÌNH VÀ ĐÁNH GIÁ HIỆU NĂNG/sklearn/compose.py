import numpy as np
import pandas as pd

class ColumnTransformer:
    def __init__(self, transformers, remainder='drop'):
        self.transformers = transformers
        self.remainder = remainder
        self.transformers_ = []

    def fit(self, X, y=None):
        self.transformers_ = []
        for name, trans, cols in self.transformers:
            if trans == 'drop':
                continue
            if isinstance(X, pd.DataFrame):
                X_subset = X[cols]
            else:
                X_subset = X[:, cols]
            trans.fit(X_subset, y)
            self.transformers_.append((name, trans, cols))
        return self

    def transform(self, X):
        outputs = []
        for name, trans, cols in self.transformers_:
            if isinstance(X, pd.DataFrame):
                X_subset = X[cols]
            else:
                X_subset = X[:, cols]
            out = trans.transform(X_subset)
            if out.ndim == 1:
                out = out.reshape(-1, 1)
            outputs.append(out)
        if len(outputs) == 0:
            return np.empty((len(X), 0), dtype=np.float64)
        return np.hstack(outputs)

    def fit_transform(self, X, y=None):
        return self.fit(X, y).transform(X)

    def get_feature_names_out(self, input_features=None):
        feature_names = []
        for name, trans, cols in self.transformers_:
            if hasattr(trans, 'get_feature_names_out'):
                names = trans.get_feature_names_out(cols)
            else:
                names = cols
            for n in names:
                feature_names.append(f"{name}__{n}")
        return np.asarray(feature_names, dtype=object)
