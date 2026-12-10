<div align="center">
  <img src="assets/formagp-lockup.svg" alt="FormaGP" width="415">
  <p><strong>Discover equations from data with a familiar Python interface.</strong></p>
  <p>
    <a href="#installation">Install</a> ·
    <a href="#quickstart">Quickstart</a> ·
    <a href="#capabilities">Capabilities</a> ·
    <a href="#architecture">Architecture</a> ·
    <a href="https://github.com/TAO-MINGYU/FormaGPCore.jl">Julia Core</a>
  </p>
</div>

## Overview

FormaGP is a scikit-learn-style interface for symbolic regression. Fit a model, inspect candidate equations at different levels of complexity, and use the selected expression for prediction or export. [FormaGPCore](https://github.com/TAO-MINGYU/FormaGPCore.jl) handles expression search, constant optimization, and dimensional checks.

<div align="center">
  <img src="assets/formagp-workflow.svg" alt="Schematic of numeric data entering symbolic search and yielding an equation" width="860">
</div>

## Installation

Install the wheel from the [0.1.0 GitHub release](https://github.com/TAO-MINGYU/FormaGP/releases/tag/0.1.0).

```bash
python -m pip install "https://github.com/TAO-MINGYU/FormaGP/releases/download/0.1.0/formagp-0.1.0-py3-none-any.whl"
```

On first import, JuliaPkg resolves the Julia environment and installs FormaGPCore from its matching `0.1.0` tag.

```bash
python -c "from formagp import FormaGPRegressor; print(FormaGPRegressor)"
```

## Quickstart

The following example recovers a compact expression from synthetic data:

```python
import numpy as np

from formagp import FormaGPRegressor

rng = np.random.default_rng(7)
X = 2.0 * rng.normal(size=(200, 3))
y = 2.4 * np.cos(X[:, 2]) + X[:, 0] ** 2 - 0.5

model = FormaGPRegressor(
    niterations=40,
    binary_operators=["+", "-", "*"],
    unary_operators=["cos"],
)

model.fit(X, y, variable_names=["x0", "x1", "x2"])

print(model)
predictions = model.predict(X)
```

After fitting, `model.equations_` exposes the discovered equation frontier, while `predict`, `sympy`, `jax`, and `pytorch` provide practical ways to reuse the selected or indexed expressions.

## Inspect the result

`model.equations_` shows the expression frontier with each candidate's loss and complexity. Use `get_best()` for the current selection or pass an equation index to `predict` and `sympy` to inspect a different candidate.

```python
print(model.equations_[["complexity", "loss", "equation"]].tail())
print(model.sympy())
```

## Capabilities

| Area | What FormaGP provides |
| --- | --- |
| Symbolic regression | Evolutionary search for compact expressions with an inspectable HOF / Pareto frontier. |
| Python workflow | A `FormaGPRegressor` interface designed around NumPy arrays and the scikit-learn style `fit` / `predict` pattern. |
| Formula types | `empirical`, `semi_theoretical`, and `theoretical` modes for progressively stronger dimensional contracts. |
| Dimensional analysis | Fit-time `X_dimensions` and `y_dimensions` metadata for `formula_type`, required in both constrained modes. |
| Automated feature engineering | An opt-in AI-Feynman-inspired surrogate branch and an opt-in FEAT-like feature-bundle branch. |
| Search-surrogate evaluation | Optional KNN offspring gating and current-data parent scoring for tournament or epsilon-lexicase, with true selected-parent verification. Disabled by default and separate from `surrogate_engine`. |
| Initialization | User `guesses` plus optional RNN-GPSR proposals before the formal FormaGPCore search. |
| Export | Callable, SymPy, NumPy, JAX, and PyTorch representations where supported by the configured expression. |

The extension layers are opt-in.

### Formula types and dimensions

Use `empirical` when the task is intentionally unconstrained by physical dimensions. For dimension-aware workflows, declare the formula type and pass dimension metadata during fitting:

```python
model = FormaGPRegressor(formula_type="theoretical", niterations=100)
model.fit(
    X,
    y,
    variable_names=["x1", "x2"],
    X_dimensions=[[1, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0]],
    y_dimensions=[1, 0, 0, 0, 0, 0, 0],
)
```

For `semi_theoretical` and `theoretical` modes, FormaGPCore performs the authoritative dimensional validation. The Python feature-engineering layer preserves candidate expressions, dimensions, and expanded complexity so that engineered variables do not become opaque free terminals.

Both constrained modes require `X_dimensions` and `y_dimensions` at fit time.
The metadata describes dimensions, accepts exponent vectors or mappings, and
does not perform unit conversion. The old unit-string and soft-penalty options
are removed; see [dimension formats and checkpoint behavior](docs/dimensions.md).

### Automated feature engineering

When explicitly enabled, FormaGP proposes structured combinations such as differences, ratios, products, normalized differences, powers, symmetry bases, and other bounded compositions. Selected validated candidates are always added to the search input while the original features are retained; the feature-engineering configuration has no separate suggest/augment mode.

```python
model = FormaGPRegressor(
    formula_type="empirical",
    auto_feature_engineering=True,
    feature_engineering_config={
        "surrogate_engine": {"enabled": True},
    },
)
```

### Search selection and child refinement

FormaGP exposes the corresponding FormaGPCore controls for epsilon-lexicase
selection and bounded refinement of newly generated children. The defaults are
adaptive MAD epsilon handling and `child_refinement="safe"`; use
`child_refinement="none"` to preserve the historical timing or
`"thorough"` when the configured optimizer budget should be used. Absolute and
relative epsilon thresholds require an explicit `epsilon` value:

```python
model = FormaGPRegressor(
    parent_selection="epsilon_lexicase",
    epsilon=0.1,
    epsilon_mode="absolute",
    child_refinement="safe",
)
```

### Complete frontend configuration reference

[FormaGPRegressor_frontend_API.py](examples/FormaGPRegressor_frontend_API.py) lists all
constructor options, fit inputs, public methods and nested configurations in an
editable Python file. It includes less common settings and compatibility aliases.
Importing or running the reference does not start a search.

Profiles use user-defined names and local operator/feature replacement priors.
Configure search operators with `binary_operators` and `unary_operators`.
`expression_spec` supports ordinary expressions and structured templates.
Each `population_profiles` entry defines a named group with a `share` of all
populations; mark its dedicated generated-feature receiver with `afe=True`.
The Python frontend searches numeric values. Custom value types remain a Julia
backend capability.

See the [frontend migration guide](docs/frontend_api_migration.md),
[loss functions](docs/loss_functions.md), [population profiles](docs/population_profiles.md),
[automatic feature engineering](docs/automatic_feature_engineering.md), [AFE receiving profiles](docs/afe_profiles.md),
[feature budgets](docs/feature_selection.md),
[training variable sampling](docs/feature_sampling.md),
[constant exponent domains](docs/exponent_policy.md), [lexicase selection](docs/lexicase.md)
and [search-surrogate evaluation](docs/search_surrogate.md) for their contracts.
Optional [search statistics](docs/search_statistics.md) report phase times,
stopping information and received evaluation bookkeeping.
The frontend source declares its matching FormaGPCore tag in `formagp/juliapkg.json`.

See the [formula recovery workflow](docs/population_profiles.md#optional-formula-proposals-and-precision-selection)
for using the formula proposal helpers with global or per-population priors.

### Optional RNN-GPSR seeding

RNN-GPSR is an optional initial-population proposal mechanism. It does not replace the formal FormaGPCore search, and every sampled expression is checked again by FormaGPCore before it can enter the search:

```bash
python -m pip install "formagp[rnn] @ https://github.com/TAO-MINGYU/FormaGP/releases/download/0.1.0/formagp-0.1.0-py3-none-any.whl"
```

<div align="center">
  <img src="assets/profile-feature-and-seed-flow.svg" alt="Features and seeds by population profile" width="860">
</div>

Raw populations use their original feature scope. An AFE-enabled population can receive a seed that uses an engineered feature when that feature is in scope.

The experimental, opt-in `profile_diverse` seed strategy divides the total budget among active
Profiles, retains evaluated expressions with their constants, and balances seed
quality with structural variety. Profile overrides can disable seeding or change
the seed/diversity fractions. The default `legacy` strategy preserves the former shared
pool and rotating-copy behavior. The experimental strategy did not pass the
registered quality, cost and strict-reproducibility acceptance gates. See [RNN-GPSR initialization](docs/rnn_gpsr.md)
for reception rules, budget accounting, diagnostics and checkpoint compatibility.

The lightweight GPSR stage has its own bounded budget. When RNN-GPSR is enabled
without overrides it uses one population of eight members, one iteration, and
four evolution cycles per iteration. These settings are independent of the
formal search budget; they can be changed with
`rnn_gpsr_populations`, `rnn_gpsr_population_size`, `rnn_gpsr_niterations`, and
`rnn_gpsr_ncycles_per_iteration`. `rnn_gpsr_cycles` is a compatibility alias for the last parameter.

```python
model = FormaGPRegressor(
    rnn_gpsr_seeding=True,
    rnn_gpsr_populations=2,
    rnn_gpsr_population_size=12,
    rnn_gpsr_niterations=2,
    rnn_gpsr_ncycles_per_iteration=6,
)
```

## Architecture

[FormaGP](https://github.com/TAO-MINGYU/FormaGP) validates Python inputs, prepares features, and exposes prediction and exports. [FormaGPCore](https://github.com/TAO-MINGYU/FormaGPCore.jl) owns evolution, candidate evaluation, dimensional constraints, constant optimization, and the Hall of Fame. The Python bridge keeps the selected equation and its feature transformations together for prediction and replay.

## Relationship to PySR

FormaGP is built from a fixed PySR 2.0.0-beta.3 source snapshot and continues to preserve upstream provenance in [NOTICE](https://github.com/TAO-MINGYU/FormaGP/blob/main/NOTICE), [VENDORING](https://github.com/TAO-MINGYU/FormaGP/blob/main/VENDORING.md), and [FORK_CHANGES](https://github.com/TAO-MINGYU/FormaGP/blob/main/FORK_CHANGES.md).

The project keeps the strengths of the PySR workflow while developing an independent package identity, backend boundary, dimensional contracts, feature-engineering extensions, and optional RNN-GPSR initialization.

For the upstream project and its algorithmic background, see [PySR](https://github.com/astroautomata/PySR) and the [PySR paper](https://arxiv.org/abs/2305.01582).

## Development

Place the Python and Julia checkouts next to each other. From the Python
checkout, install the frontend in editable mode and bind its JuliaPkg
configuration to the local Core before importing it:

```bash
python -m pip install --editable .
python formagp/test/generate_dev_juliapkg.py formagp/juliapkg.json ../FormaGPCore.jl
python -c "from formagp import FormaGPCore; print(FormaGPCore)"
```



## Citation

For software citations, use the metadata in [CITATION.cff](CITATION.cff).
FormaGP preserves upstream attribution and explains the relationship to PySR in
[NOTICE](NOTICE), [VENDORING.md](VENDORING.md), and [FORK_CHANGES.md](FORK_CHANGES.md).

## License

FormaGP is released under the [Apache License 2.0](https://github.com/TAO-MINGYU/FormaGP/blob/main/LICENSE). It is an independent project and is not an official release of PySR or SymbolicRegression.jl.
