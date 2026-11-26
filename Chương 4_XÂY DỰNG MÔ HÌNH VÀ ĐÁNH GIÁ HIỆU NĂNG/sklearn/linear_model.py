import numpy as np

class LinearRegression:
    def __init__(self, fit_intercept=True):
        self.fit_intercept = fit_intercept
        self.coef_ = None
        self.intercept_ = 0.0

    def fit(self, X, y):
        X_mat = np.asarray(X, dtype=np.float64)
        y_vec = np.asarray(y, dtype=np.float64)
        n, p = X_mat.shape

        if self.fit_intercept:
            X_design = np.column_stack([np.ones(n, dtype=np.float64), X_mat])
            beta, _, _, _ = np.linalg.lstsq(X_design, y_vec, rcond=None)
            self.intercept_ = float(beta[0])
            self.coef_ = np.asarray(beta[1:], dtype=np.float64)
        else:
            beta, _, _, _ = np.linalg.lstsq(X_mat, y_vec, rcond=None)
            self.intercept_ = 0.0
            self.coef_ = np.asarray(beta, dtype=np.float64)
        return self

    def predict(self, X):
        X_mat = np.asarray(X, dtype=np.float64)
        return X_mat @ self.coef_ + self.intercept_

class Ridge:
    def __init__(self, alpha=1.0, fit_intercept=True):
        self.alpha = float(alpha)
        self.fit_intercept = fit_intercept
        self.coef_ = None
        self.intercept_ = 0.0

    def fit(self, X, y):
        X_mat = np.asarray(X, dtype=np.float64)
        y_vec = np.asarray(y, dtype=np.float64)
        n, p = X_mat.shape

        if self.fit_intercept:
            X_design = np.column_stack([np.ones(n, dtype=np.float64), X_mat])
            I = np.eye(p + 1, dtype=np.float64)
            I[0, 0] = 0.0
            XtX = X_design.T @ X_design
            Xty = X_design.T @ y_vec
            beta = np.linalg.solve(XtX + self.alpha * I, Xty)
            self.intercept_ = float(beta[0])
            self.coef_ = np.asarray(beta[1:], dtype=np.float64)
        else:
            I = np.eye(p, dtype=np.float64)
            XtX = X_mat.T @ X_mat
            Xty = X_mat.T @ y_vec
            beta = np.linalg.solve(XtX + self.alpha * I, Xty)
            self.intercept_ = 0.0
            self.coef_ = np.asarray(beta, dtype=np.float64)
        return self

    def predict(self, X):
        X_mat = np.asarray(X, dtype=np.float64)
        return X_mat @ self.coef_ + self.intercept_
