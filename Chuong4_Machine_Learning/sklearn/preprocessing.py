import numpy as np
import pandas as pd

class StandardScaler:
    def __init__(self, with_mean=True, with_std=True):
        self.with_mean = with_mean
        self.with_std = with_std
        self.mean_ = None
        self.scale_ = None
        self.feature_names_in_ = None

    def fit(self, X, y=None):
        if isinstance(X, pd.DataFrame):
            self.feature_names_in_ = np.array(X.columns)
            X_mat = X.to_numpy(dtype=np.float64, copy=True)
        else:
            X_mat = np.asarray(X, dtype=np.float64)
        
        self.mean_ = np.mean(X_mat, axis=0) if self.with_mean else np.zeros(X_mat.shape[1])
        var = np.var(X_mat, axis=0)
        self.scale_ = np.sqrt(var).copy() if self.with_std else np.ones(X_mat.shape[1])
        self.scale_[self.scale_ == 0] = 1.0
        return self

    def transform(self, X):
        if isinstance(X, pd.DataFrame):
            X_mat = X.to_numpy(dtype=np.float64, copy=True)
        else:
            X_mat = np.asarray(X, dtype=np.float64)
        return (X_mat - self.mean_) / self.scale_

    def fit_transform(self, X, y=None):
        return self.fit(X, y).transform(X)

    def get_feature_names_out(self, input_features=None):
        if input_features is not None:
            return np.asarray(input_features, dtype=object)
        if self.feature_names_in_ is not None:
            return self.feature_names_in_
        return np.array([f"x{i}" for i in range(len(self.mean_))], dtype=object)

class OneHotEncoder:
    def __init__(self, handle_unknown='ignore', drop=None, sparse_output=False):
        self.handle_unknown = handle_unknown
        self.drop = drop
        self.sparse_output = sparse_output
        self.categories_ = []
        self.feature_names_in_ = None

    def fit(self, X, y=None):
        if isinstance(X, pd.DataFrame):
            self.feature_names_in_ = np.array(X.columns)
            cols = [X[col].to_numpy() for col in X.columns]
        else:
            X_mat = np.asarray(X)
            cols = [X_mat[:, j] for j in range(X_mat.shape[1])]
            self.feature_names_in_ = np.array([f"x{j}" for j in range(len(cols))])

        self.categories_ = []
        for col in cols:
            cats = np.unique(col[~pd.isna(col)])
            try:
                cats = np.sort(cats)
            except Exception:
                cats = np.array(sorted(list(cats), key=str))
            self.categories_.append(cats)
        return self

    def transform(self, X):
        if isinstance(X, pd.DataFrame):
            cols = [X[col].to_numpy() for col in X.columns]
        else:
            X_mat = np.asarray(X)
            cols = [X_mat[:, j] for j in range(X_mat.shape[1])]

        encoded_cols = []
        for j, (col, cats) in enumerate(zip(cols, self.categories_)):
            for cat in cats:
                encoded_cols.append((col == cat).astype(np.float64))
        if len(encoded_cols) == 0:
            return np.empty((len(cols[0]), 0), dtype=np.float64)
        return np.column_stack(encoded_cols)

    def fit_transform(self, X, y=None):
        return self.fit(X, y).transform(X)

    def get_feature_names_out(self, input_features=None):
        names = input_features if input_features is not None else self.feature_names_in_
        out = []
        for name, cats in zip(names, self.categories_):
            for cat in cats:
                out.append(f"{name}_{cat}")
        return np.asarray(out, dtype=object)

class OrdinalEncoder:
    def __init__(self, categories='auto', handle_unknown='use_encoded_value', unknown_value=np.nan):
        self.categories = categories
        self.handle_unknown = handle_unknown
        self.unknown_value = unknown_value
        self.categories_ = []
        self.feature_names_in_ = None

    def fit(self, X, y=None):
        if isinstance(X, pd.DataFrame):
            self.feature_names_in_ = np.array(X.columns)
            cols = [X[col].to_numpy() for col in X.columns]
        else:
            X_mat = np.asarray(X)
            cols = [X_mat[:, j] for j in range(X_mat.shape[1])]
            self.feature_names_in_ = np.array([f"x{j}" for j in range(len(cols))])

        if self.categories == 'auto':
            self.categories_ = [np.sort(np.unique(c)) for c in cols]
        else:
            self.categories_ = [np.asarray(c) for c in self.categories]
        return self

    def transform(self, X):
        if isinstance(X, pd.DataFrame):
            cols = [X[col].to_numpy() for col in X.columns]
        else:
            X_mat = np.asarray(X)
            cols = [X_mat[:, j] for j in range(X_mat.shape[1])]

        res = []
        for col, cats in zip(cols, self.categories_):
            mapping = {cat: idx for idx, cat in enumerate(cats)}
            out_col = np.array([mapping.get(val, self.unknown_value) for val in col], dtype=np.float64)
            res.append(out_col)
        return np.column_stack(res)

    def fit_transform(self, X, y=None):
        return self.fit(X, y).transform(X)

    def get_feature_names_out(self, input_features=None):
        if input_features is not None:
            return np.asarray(input_features, dtype=object)
        return self.feature_names_in_
