import inspect
import os
import unittest

from formagp import FormaGPRegressor

DEFAULT_PARAMS = inspect.signature(FormaGPRegressor.__init__).parameters
DEFAULT_NITERATIONS = DEFAULT_PARAMS["niterations"].default
DEFAULT_POPULATIONS = DEFAULT_PARAMS["populations"].default
DEFAULT_NCYCLES = 380  # FormaGPCore default for an untimed search.

skip_if_beartype = unittest.skipIf(
    os.environ.get("FORMAGP_USE_BEARTYPE", "0") == "1",
    "Skipping because beartype would fail test",
)
