import numpy as np

class Pipeline:
    def __init__(self, steps):
        self.steps = steps
        self.named_steps = dict(steps)

    def fit(self, X, y=None, **fit_params):
        Xt = X
        for name, step in self.steps[:-1]:
            if step is not None:
                Xt = step.fit_transform(Xt, y)
        final_step = self.steps[-1][1]
        final_step.fit(Xt, y, **fit_params)
        return self

    def predict(self, X):
        Xt = X
        for name, step in self.steps[:-1]:
            if step is not None:
                Xt = step.transform(Xt)
        final_step = self.steps[-1][1]
        return final_step.predict(Xt)

    def fit_transform(self, X, y=None, **fit_params):
        Xt = X
        for name, step in self.steps[:-1]:
            if step is not None:
                Xt = step.fit_transform(Xt, y)
        final_step = self.steps[-1][1]
        if hasattr(final_step, 'fit_transform'):
            return final_step.fit_transform(Xt, y, **fit_params)
        else:
            final_step.fit(Xt, y, **fit_params)
            return final_step.predict(Xt)
