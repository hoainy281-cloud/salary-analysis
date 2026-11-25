import numpy as np

class RandomForestRegressor:
    def __init__(self, n_estimators=30, max_depth=12, min_samples_split=20, max_features='sqrt', random_state=42, n_jobs=-1):
        self.n_estimators = int(n_estimators)
        self.max_depth = int(max_depth)
        self.min_samples_split = int(min_samples_split)
        self.max_features = max_features
        self.random_state = random_state
        self.n_jobs = n_jobs
        self.trees = []
        self.feature_importances_ = None

    def fit(self, X, y):
        X_mat = np.asarray(X, dtype=np.float64)
        y_vec = np.asarray(y, dtype=np.float64)
        n_samples, n_features = X_mat.shape
        rng = np.random.RandomState(self.random_state)

        if self.max_features == 'sqrt':
            m_try = max(1, int(np.sqrt(n_features)))
        elif isinstance(self.max_features, int):
            m_try = min(n_features, max(1, self.max_features))
        else:
            m_try = n_features

        self.trees = []
        self.feature_importances_ = np.zeros(n_features, dtype=np.float64)

        for _ in range(self.n_estimators):
            boot_idx = rng.choice(n_samples, size=int(n_samples * 0.75), replace=True)
            X_b = X_mat[boot_idx]
            y_b = y_vec[boot_idx]
            tree, importances = self._build_tree(X_b, y_b, depth=0, rng=rng, m_try=m_try)
            self.trees.append(tree)
            self.feature_importances_ += importances

        tot = np.sum(self.feature_importances_)
        if tot > 0:
            self.feature_importances_ /= tot
        return self

    def _build_tree(self, X, y, depth, rng, m_try):
        n_samples, n_features = X.shape
        mean_val = float(np.mean(y))
        var_val = float(np.var(y))
        importances = np.zeros(n_features, dtype=np.float64)

        if depth >= self.max_depth or n_samples < self.min_samples_split or var_val < 1e-4:
            return {'leaf': True, 'val': mean_val}, importances

        feat_sub = rng.choice(n_features, size=m_try, replace=False)
        best_red = 0.0
        best_feat = -1
        best_th = 0.0
        total_sse = var_val * n_samples

        for feat in feat_sub:
            col = X[:, feat]
            uniques = np.unique(col)
            if len(uniques) <= 1:
                continue
            if len(uniques) > 12:
                thresholds = np.percentile(uniques, np.linspace(10, 90, 8))
            else:
                thresholds = (uniques[:-1] + uniques[1:]) / 2.0

            for th in thresholds:
                left_mask = col <= th
                n_l = np.sum(left_mask)
                n_r = n_samples - n_l
                if n_l < 5 or n_r < 5:
                    continue
                y_l = y[left_mask]
                y_r = y[~left_mask]
                sse_l = np.sum((y_l - np.mean(y_l)) ** 2)
                sse_r = np.sum((y_r - np.mean(y_r)) ** 2)
                red = total_sse - (sse_l + sse_r)
                if red > best_red:
                    best_red = red
                    best_feat = feat
                    best_th = th

        if best_red <= 0.0 or best_feat == -1:
            return {'leaf': True, 'val': mean_val}, importances

        importances[best_feat] += best_red
        left_mask = X[:, best_feat] <= best_th
        left_child, left_imp = self._build_tree(X[left_mask], y[left_mask], depth + 1, rng, m_try)
        right_child, right_imp = self._build_tree(X[~left_mask], y[~left_mask], depth + 1, rng, m_try)
        importances += left_imp + right_imp

        return {'leaf': False, 'feat': best_feat, 'th': best_th, 'left': left_child, 'right': right_child}, importances

    def predict(self, X):
        X_mat = np.asarray(X, dtype=np.float64)
        preds = np.zeros((len(self.trees), len(X_mat)), dtype=np.float64)
        for i, tree in enumerate(self.trees):
            preds[i] = [self._predict_one(x, tree) for x in X_mat]
        return np.mean(preds, axis=0)

    def _predict_one(self, x, node):
        if node['leaf']:
            return node['val']
        if x[node['feat']] <= node['th']:
            return self._predict_one(x, node['left'])
        return self._predict_one(x, node['right'])
