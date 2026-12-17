"""Numeric frontend contract and share-based profile boundary regressions."""

import importlib.util
import inspect
import pickle
import re
from pathlib import Path

import numpy as np
import pytest
from sklearn.base import clone

import formagp
from formagp import ExpressionSpec, FormaGPRegressor, TemplateExpressionSpec
from formagp.afe_profile import normalize_profiles

REMOVED = ("operators", "type_spec", "population_profile_groups", "afe_profile")


@pytest.mark.parametrize("name", REMOVED)
@pytest.mark.parametrize("value", [None, {}])
def test_removed_constructor_options_fail_even_when_none(name, value):
    with pytest.raises(TypeError, match=name):
        FormaGPRegressor(**{name: value})


@pytest.mark.parametrize("name", REMOVED)
def test_removed_options_absent_from_sklearn_and_loading(name, tmp_path):
    model = FormaGPRegressor()
    assert name not in inspect.signature(FormaGPRegressor).parameters
    assert name not in inspect.signature(FormaGPRegressor.from_file).parameters
    assert name not in model.get_params()
    with pytest.raises(ValueError, match=name):
        model.set_params(**{name: None})
    with pytest.raises(TypeError, match=name):
        FormaGPRegressor.from_file(run_directory=tmp_path, **{name: None})


def test_estimator_help_matches_public_constructor():
    doc = inspect.getdoc(FormaGPRegressor)
    assert "FormaGPCore" in doc
    params = doc.split("Parameters\n", 1)[1].split("Attributes\n", 1)[0]
    documented = set(re.findall(r"^(\w+) *:", params, flags=re.MULTILINE))
    assert documented == set(FormaGPRegressor().get_params(deep=False))


def test_custom_type_not_exported_or_packaged():
    assert "TypeSpec" not in formagp.__all__
    assert not hasattr(formagp, "TypeSpec")
    assert importlib.util.find_spec("formagp.type_specs") is None
    assert (
        "type_spec_runtime" not in inspect.signature(FormaGPRegressor.get_hof).parameters
    )


@pytest.mark.parametrize(
    "spec",
    [
        None,
        ExpressionSpec(),
        TemplateExpressionSpec(
            combine="f(x) + p[1]",
            expressions=["f"],
            variable_names=["x"],
            parameters={"p": 1},
        ),
    ],
)
def test_expression_spec_preserved_with_constructor_clone(spec):
    model = FormaGPRegressor(expression_spec=spec)
    copied = clone(model)
    assert type(copied.expression_spec_) is type(model.expression_spec_)
    if not isinstance(spec, ExpressionSpec):
        assert copied.expression_spec == spec


def test_profile_clone_does_not_mutate_user_share_or_matrices():
    profiles = [
        {"name": "first", "share": 0.3, "feature_affinity": np.eye(2)},
        {"name": "second", "share": 0.7},
    ]
    model = FormaGPRegressor(populations=10, population_profiles=profiles)
    assert model.get_params()["population_profiles"] is profiles
    normalized = normalize_profiles(profiles, 10)
    assert normalized is not profiles
    assert "afe" not in profiles[0]
    copied = clone(model)
    assert copied.population_profiles[0]["share"] == 0.3
    np.testing.assert_array_equal(
        copied.population_profiles[0]["feature_affinity"], np.eye(2)
    )
    assert copied.population_profiles is not profiles


@pytest.mark.parametrize(
    "share", [0, -0.1, np.nan, np.inf, -np.inf, True, None, "bad", 10**400]
)
def test_invalid_share_rejected(share):
    with pytest.raises(ValueError, match="share"):
        FormaGPRegressor(
            populations=1, population_profiles=[{"name": "a", "share": share}]
        )


@pytest.mark.parametrize("flag", [None, 0, 1, "yes", [], np.bool_(True)])
def test_afe_flag_is_a_real_bool(flag):
    with pytest.raises(TypeError, match="afe.*bool"):
        FormaGPRegressor(
            populations=1, population_profiles=[{"name": "a", "share": 1, "afe": flag}]
        )


@pytest.mark.parametrize("name", [None, "", "  ", 1])
def test_profile_name_required(name):
    with pytest.raises(ValueError, match="nonempty string name"):
        FormaGPRegressor(populations=1, population_profiles=[{"name": name, "share": 1}])


@pytest.mark.parametrize(
    "field",
    [
        "id",
        "role",
        "allow_afe",
        "mutation_weights",
        "crossover_weights",
        "exploration_floor",
        "operator_preference_strength",
    ],
)
def test_obsolete_profile_fields_rejected(field):
    with pytest.raises(ValueError, match="Unsupported population profile"):
        FormaGPRegressor(
            populations=1, population_profiles=[{"name": "a", "share": 1, field: None}]
        )


@pytest.mark.parametrize(
    "entries,pattern",
    [
        ([], "empty"),
        (["bad"], "mappings"),
        ([{"name": "a"}], "define share"),
        ([{"name": "a", "share": 0.5}], "sum to 1"),
        ([{"name": "a", "share": 0.5}, {"name": "a", "share": 0.5}], "unique"),
        ([{"name": "a", "share": 0.5}, {"name": "b", "share": 0.5}], "at least"),
    ],
)
def test_profile_group_boundaries(entries, pattern):
    with pytest.raises((ValueError, TypeError), match=pattern):
        FormaGPRegressor(populations=1, population_profiles=entries)


@pytest.mark.parametrize(
    "matrix",
    [np.ones((2, 3)), np.zeros((0, 0)), [[1, -1], [1, 1]], [[1, np.nan], [1, 1]]],
)
def test_profile_feature_matrix_validation(matrix):
    with pytest.raises(ValueError, match="Profile feature_affinity"):
        FormaGPRegressor(
            populations=1,
            population_profiles=[{"name": "a", "share": 1, "feature_affinity": matrix}],
        )


@pytest.mark.parametrize(
    "enabled,flags", [(True, [False]), (True, [True, True]), (False, [True])]
)
def test_exactly_one_receiver_only_with_afe(enabled, flags):
    profiles = [
        {"name": str(i), "share": 1 / len(flags), "afe": f} for i, f in enumerate(flags)
    ]
    with pytest.raises(ValueError, match="afe|AFE"):
        FormaGPRegressor(
            populations=len(flags),
            population_profiles=profiles,
            auto_feature_engineering=enabled,
        )


def test_bad_profile_after_set_params_preserves_fitted_state(tmp_path):
    model = FormaGPRegressor(populations=1, output_directory=str(tmp_path / "not-created"))
    marker = object()
    model.equations_ = marker
    model.set_params(population_profiles=[{"name": "bad", "share": 0.5}])
    with pytest.raises(ValueError, match="sum to 1"):
        model.fit(np.ones((10, 2)), np.ones(10))
    assert model.equations_ is marker
    assert not Path(model.output_directory).exists()


def test_numeric_checkpoint_discards_removed_defaults_and_translates_operators():
    state = FormaGPRegressor().__getstate__()
    state.update(
        type_spec=None,
        operators={1: ["sin"], 2: ["+"]},
        population_profile_groups=None,
        afe_profile=None,
    )
    restored = FormaGPRegressor.__new__(FormaGPRegressor)
    restored.__setstate__(state)
    assert restored.unary_operators == ["sin"] and restored.binary_operators == ["+"]
    assert not set(REMOVED).intersection(restored.__dict__)
    assert not set(REMOVED).intersection(
        pickle.loads(pickle.dumps(restored)).get_params()
    )
    assert "_checkpoint_schema_version" in state


def test_numeric_checkpoint_translates_old_groups_and_receiver():
    state = FormaGPRegressor(auto_feature_engineering=True).__getstate__()
    state.update(
        population_profile_groups=[
            {"name": "raw", "share": 0.6},
            {"name": "generated", "share": 0.4},
        ],
        afe_profile="generated",
    )
    restored = FormaGPRegressor.__new__(FormaGPRegressor)
    restored.__setstate__(state)
    assert [p["afe"] for p in restored.population_profiles] == [False, True]
    clone(restored)


def test_legacy_per_population_checkpoint_can_load_but_cannot_resume():
    state = FormaGPRegressor().__getstate__()
    state.update(population_profiles=[{"name": "old"}], warm_start=True)
    restored = FormaGPRegressor.__new__(FormaGPRegressor)
    restored.__setstate__(state)
    restored.equations_ = "retained"
    with pytest.raises(ValueError, match="Legacy per-population"):
        restored.fit(np.ones((8, 1)), np.ones(8))
    assert restored.equations_ == "retained"


@pytest.mark.parametrize(
    "state_update",
    [
        {"type_spec": object()},
        {"_type_spec_runtime_definition_": object()},
        {"operators": {3: ["muladd"]}},
    ],
)
def test_removed_capability_checkpoints_fail_explicitly(state_update):
    state = FormaGPRegressor().__getstate__()
    state.update(state_update)
    with pytest.raises(ValueError, match="no longer supported"):
        FormaGPRegressor.__new__(FormaGPRegressor).__setstate__(state)


def test_tiny_positive_share_fails_before_reset():
    with pytest.raises(ValueError, match="at least one population"):
        FormaGPRegressor(
            populations=2,
            population_profiles=[
                {"name": "tiny", "share": 0.01},
                {"name": "large", "share": 0.99},
            ],
        )


def test_complete_editable_reference_matches_constructor_and_sources():
    import ast
    import hashlib
    import runpy

    root = Path(formagp.__file__).resolve().parent.parent
    reference = root / "examples/FormaGPRegressor_frontend_API.py"
    if not reference.exists():
        pytest.skip("Editable source reference is not included in the installed wheel")
    data = runpy.run_path(str(reference))
    signature = inspect.signature(FormaGPRegressor)
    expected = {
        name
        for name, p in signature.parameters.items()
        if p.kind is not inspect.Parameter.VAR_KEYWORD
    }
    assert set(data["CONSTRUCTOR_PARAMETER_NAMES"]) == expected
    assert data["CONSTRUCTOR_PARAMETER_COUNT"] == len(expected) == 174
    tree = ast.parse(reference.read_text())
    builder = next(
        n
        for n in tree.body
        if isinstance(n, ast.FunctionDef) and n.name == "build_model"
    )
    call = next(
        n
        for n in ast.walk(builder)
        if isinstance(n, ast.Call)
        and isinstance(n.func, ast.Name)
        and n.func.id == "FormaGPRegressor"
    )
    assert {k.arg for k in call.keywords} == expected
    for k in call.keywords:
        assert ast.literal_eval(k.value) == signature.parameters[k.arg].default
    for engine in (formagp.SurrogateEngineConfig, formagp.FEATEngineConfig):
        config = next(
            n
            for n in ast.walk(tree)
            if isinstance(n, ast.Call)
            and isinstance(n.func, ast.Name)
            and n.func.id == engine.__name__
        )
        assert {k.arg for k in config.keywords} == set(inspect.signature(engine).parameters)
    assert data["build_feature_engineering_config"]() == formagp.FeatureEngineeringConfig()
    for name, digest in data["SOURCE_SHA256"].items():
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name
