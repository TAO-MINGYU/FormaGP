import unittest

import numpy as np

from formagp import FormaGPRegressor


class TestWeightedProjection(unittest.TestCase):
    def test_weighted_fit_with_column_costs(self):
        rng = np.random.default_rng(238)
        train = rng.uniform(0.2, 2.0, size=(120, 4))
        check = rng.uniform(0.1, 2.5, size=(60, 4))

        def signal(x):
            return 1.7 * np.cos(x[:, 1] - np.sin(x[:, 3])) + 0.64 * np.sqrt(x[:, 0])

        model = FormaGPRegressor(
            binary_operators=["+", "-", "*"],
            unary_operators=["sin", "cos", "sqrt"],
            precision=64,
            model_selection="accuracy",
            populations=2,
            population_size=30,
            niterations=1,
            ncycles_per_iteration=2,
            parallelism="serial",
            random_state=204,
            deterministic=True,
            temp_equation_file=True,
            verbosity=0,
            progress=False,
        )
        model.fit(
            train,
            signal(train),
            weights=train[:, 2] ** 2,
            complexity_of_variables=[1, 4, 2, 1],
        )
        np.testing.assert_allclose(model.predict(check), signal(check), atol=1e-9)
