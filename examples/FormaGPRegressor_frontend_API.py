# Includes legacy parameter mappings adapted from PySR 2.0.0-beta.3 for FormaGP.
"""FormaGPRegressor frontend API configuration reference.

This version follows the current FormaGP numerical frontend API.
It covers all 174 explicit constructor parameters, including rarely used options,
and documents fit, public methods, nested configurations, and output attributes.
See docs/frontend_parameters.md for the parameter guide.

Edit the configuration in build_model(), call model = build_model(), and then
call fit_model(model, X, y). Each nested configuration is a standalone example.
Pass its return value to the corresponding constructor parameter to enable it.
Running or importing this file directly leaves FormaGP, Julia, and the search unstarted.
All build_model defaults come from the actual Python constructor signature.
None leaves the override unspecified. The backend may still enable the feature,
and its resolved default may differ from the Python parameter default.

The frontend implementation is in formagp/sr.py. Install the current frontend with
its matching FormaGPCore before using the examples. This file leaves PYTHONPATH,
the Julia project, thread counts, the environment, and the source files unchanged.
"""

from __future__ import annotations


# region FormaGPRegressor: all explicit constructor options
def build_model():
    """Return a FormaGPRegressor with editable configuration without calling fit."""
    from formagp import FormaGPRegressor

    return FormaGPRegressor(
        # region Expression structure, operators, and search space
        binary_operators=None,
        unary_operators=None,
        expression_spec=None,
        maxsize=30,
        maxdepth=None,
        # endregion
        # region Main populations, profiles, and search size
        niterations=100,
        populations=31,
        population_profiles=None,
        population_size=27,
        ncycles_per_iteration=None,
        # endregion
        # region Loss, dimensional policy, and final model selection
        loss_function=None,
        loss_scale="log",
        loss_preset="default",
        uncertainty_mode="none",
        robust_delta=1.0,
        student_nu=4.0,
        model_selection="best",
        model_selection_loss_tolerance=0.0,
        formula_type="empirical",
        # endregion
        # region Complexity, structural constraints, and exponent limits
        parsimony=0.0,
        constraints=None,
        exponent_mode=None,
        exponent_range=None,
        exponent_max_denominator=None,
        nested_constraints=None,
        complexity_of_operators=None,
        complexity_of_constants=None,
        complexity_mapping=None,
        warmup_maxsize_by=None,
        use_frequency=True,
        use_frequency_in_tournament=True,
        adaptive_parsimony_scaling=1040.0,
        should_simplify=True,
        # endregion
        # region Mutation, crossover, and affinity
        weight_add_node=None,
        weight_insert_node=None,
        weight_delete_node=None,
        weight_do_nothing=None,
        weight_mutate_constant=None,
        weight_mutate_operator=None,
        weight_mutate_feature=None,
        weight_swap_operands=None,
        weight_rotate_tree=None,
        weight_randomize=None,
        weight_simplify=None,
        weight_optimize=None,
        weight_backsolve=None,
        semantic_backprop=None,
        weight_semantic_backprop=0.0,
        weight_semantic_crossover=0.0,
        crossover_probability=0.2,
        annealing=True,
        alpha=3.17,
        perturbation_factor=0.129,
        probability_negate_constant=0.00743,
        skip_mutation_failures=True,
        mutation_affinity="family",
        mutation_affinity_strength=4.0,
        mutation_affinity_exploration=0.2,
        operator_affinity=None,
        operator_generation_weights=None,
        operator_generation_exploration=0.2,
        # endregion
        # region Parent selection, lexicase, and population survival
        tournament_selection_n=15,
        tournament_selection_p=0.982,
        parent_selection="epsilon_lexicase",
        epsilon=None,
        epsilon_mode="mad",
        survival_strategy="age_fitness_pareto",
        # endregion
        # region Constant optimization and parent-offspring competition
        optimizer_algorithm="BFGS",
        optimizer_nrestarts=2,
        optimizer_f_calls_limit=None,
        optimize_probability=0.14,
        optimizer_iterations=8,
        should_optimize_constants=True,
        child_refinement="safe",
        # endregion
        # region Population migration, HOF, and seed injection
        fraction_replaced=0.00036,
        fraction_replaced_hof=0.0614,
        fraction_replaced_guesses=0.001,
        migration=True,
        hof_migration=True,
        migration_policy="best_only",
        migration_intra_profile_weight=0.6,
        migration_inter_profile_weight=0.4,
        topn=12,
        # endregion
        # region Data preprocessing and the AFE switch
        select_k_features=None,
        feature_sampling="uniform",
        auto_feature_engineering=False,
        feature_engineering_config=None,
        # endregion
        # region Stopping conditions
        max_evals=None,
        timeout_in_seconds=None,
        early_stop_condition=None,
        # endregion
        # region Parallel execution, performance, and search surrogates
        parallelism=None,
        procs=None,
        cluster_manager=None,
        heap_size_hint_in_bytes=None,
        worker_timeout=None,
        worker_imports=None,
        batching="auto",
        batch_size=None,
        precision=32,
        fast_cycle=False,
        turbo=False,
        bumper=False,
        autodiff_backend=None,
        search_surrogate_enabled=False,
        search_surrogate_model="knn",
        search_surrogate_warmup_evals=32,
        search_surrogate_true_eval_fraction=0.25,
        search_surrogate_exploration_fraction=0.15,
        search_surrogate_uncertainty_scale=0.25,
        search_surrogate_reject_margin=0.05,
        search_surrogate_probe_size=64,
        search_surrogate_neighbors=8,
        search_surrogate_max_samples=2048,
        search_surrogate_stages=("offspring",),
        search_surrogate_parent_mode="current_surrogate",
        search_surrogate_parent_max_samples=128,
        search_surrogate_parent_max_bytes=67108864,
        # endregion
        # region Randomness, search state reuse, and user-provided seeds
        random_state=None,
        deterministic=False,
        warm_start=False,
        guesses=None,
        # endregion
        # region RNN-GPSR seeding and neural feedback
        rnn_gpsr_seeding=False,
        rnn_gpsr_seed_strategy="legacy",
        rnn_gpsr_diversity_fraction=0.25,
        rnn_gpsr_seed_fraction=0.5,
        rnn_gpsr_candidate_count=160,
        rnn_gpsr_proposal_count=160,
        rnn_gpsr_populations=1,
        rnn_gpsr_population_size=8,
        rnn_gpsr_niterations=1,
        rnn_gpsr_ncycles_per_iteration=None,
        rnn_gpsr_cycles=None,
        rnn_gpsr_rounds=3,
        rnn_gpsr_feedback_fraction=0.2,
        rnn_gpsr_quality_gate=True,
        rnn_gpsr_maxsize=None,
        rnn_hidden_size=32,
        rnn_cell="lstm",
        rnn_embedding_size=16,
        rnn_num_layers=1,
        rnn_learning_rate=0.001,
        rnn_weight_decay=0.0001,
        rnn_epochs=64,
        rnn_patience=12,
        rnn_entropy_weight=0.005,
        rnn_validation_fraction=0.2,
        rnn_min_validation_spearman=0.05,
        rnn_top_fraction=0.2,
        rnn_rank_loss_weight=0.35,
        rnn_elite_supervision_weight=0.15,
        rnn_diversity_weight=0.02,
        rnn_length_penalty=0.0,
        rnn_sampling_temperature=1.0,
        rnn_sampling_top_k=0,
        rnn_sampling_top_p=1.0,
        rnn_replay_fraction=0.25,
        # endregion
        # region Progress, logging, and display
        verbosity=1,
        update_verbosity=None,
        print_precision=5,
        progress=True,
        return_statistics=False,
        logger_spec=None,
        input_stream="stdin",
        # endregion
        # region Dependencies and temporary files
        temp_equation_file=False,
        tempdir=None,
        delete_tempfiles=True,
        update=False,
        # endregion
        # region Output paths and export configuration
        output_directory=None,
        run_id=None,
        output_jax_format=False,
        output_torch_format=False,
        extra_sympy_mappings=None,
        extra_torch_mappings=None,
        extra_jax_mappings=None,
        # endregion
    )


# endregion


# region fit: all inputs
def fit_model(
    model,
    X,
    y,
    *,
    weights=None,
    sigma=None,
    sigma_minus=None,
    sigma_plus=None,
    variable_names=None,
    complexity_of_variables=None,
    feature_affinity=None,
    X_dimensions=None,
    y_dimensions=None,
):
    """Train only when called explicitly. Load X and y with your own data-loading code."""
    return model.fit(
        X=X,
        y=y,
        weights=weights,
        sigma=sigma,
        sigma_minus=sigma_minus,
        sigma_plus=sigma_plus,
        variable_names=variable_names,
        complexity_of_variables=complexity_of_variables,
        feature_affinity=feature_affinity,
        X_dimensions=X_dimensions,
        y_dimensions=y_dimensions,
    )


# endregion


# region Profiles: all fields and an AFE recipient example
def population_profiles_example():
    """Pass the return value as population_profiles. afe=True marks the group that receives generated features."""
    return [
        {
            "name": "raw",
            "share": 0.6,
            "afe": False,
            "operator_affinity": None,
            "feature_affinity": None,
            "forbidden_features": [],
            "rnn_gpsr_seeding": None,
            "rnn_gpsr_seed_fraction": None,
            "rnn_gpsr_diversity_fraction": None,
            "weight_add_node": None,
            "weight_insert_node": None,
            "weight_delete_node": None,
            "weight_do_nothing": None,
            "weight_mutate_constant": None,
            "weight_mutate_operator": None,
            "weight_mutate_feature": None,
            "weight_swap_operands": None,
            "weight_rotate_tree": None,
            "weight_randomize": None,
            "weight_simplify": None,
            "weight_optimize": None,
            "weight_backsolve": None,
            "semantic_backprop": None,
            "weight_semantic_backprop": None,
            "weight_semantic_crossover": None,
            "migration_intra_profile_weight": None,
            "migration_inter_profile_weight": None,
            "crossover_probability": None,
            "annealing": None,
            "alpha": None,
            "perturbation_factor": None,
            "probability_negate_constant": None,
            "skip_mutation_failures": None,
            "mutation_affinity": None,
            "mutation_affinity_strength": None,
            "mutation_affinity_exploration": None,
        },
        {
            "name": "engineered",
            "share": 0.4,
            "afe": True,
            "operator_affinity": None,
            "feature_affinity": None,
            "forbidden_features": [],
        },
    ]


def feature_affinity_builder_example(names):
    """Build a complete square matrix from the final column names when the number of generated columns is unknown. Adjust target column weights as needed."""
    import numpy as np

    weights = np.ones((len(names), len(names)))
    return weights


def operator_affinity_example():
    """This example uses unary_operators=[] and binary_operators=["+", "*", "/"]."""
    import numpy as np

    return {
        1: np.zeros((0, 0)),
        2: np.array([[1, 1, 1], [1, 1, 5], [1, 5, 1]], dtype=float),
    }


# endregion


# region AFE: top-level options and all fields for both generation engines
def build_feature_engineering_config():
    """Return an AFE configuration with the surrogate enabled and FEAT disabled by default. This function only creates the configuration."""
    from formagp import FEATEngineConfig, FeatureEngineeringConfig, SurrogateEngineConfig

    return FeatureEngineeringConfig(
        # region surrogate_engine: all 57 fields
        surrogate_engine=SurrogateEngineConfig(
            enabled=True,
            candidate_operators=("sub", "add", "mul", "div"),
            composition_operators=(),
            candidate_unary_operators=(
                "square",
                "cube",
                "sqrt_abs",
                "reciprocal",
                "abs",
                "log_abs",
                "exp",
                "sin",
                "cos",
            ),
            enable_pairwise_symmetry=True,
            enable_unary_composition=True,
            enable_recursive_composition=True,
            enable_separability=True,
            enable_parameterized_symmetry=True,
            enable_power_composition=True,
            enable_structural_basis=True,
            enable_anti_invariance=True,
            enable_gradient_probes=True,
            enable_structural_unary_basis=True,
            enable_elementary_symmetric_basis=True,
            enable_dimensionless_basis=True,
            enable_permutation_basis=True,
            gradient_min_score=0.85,
            gradient_step_fraction=0.001,
            max_gradient_pairs=128,
            max_structural_candidates=256,
            structural_min_score=0.1,
            power_exponents=(0.5, 1.5, 2.5, -0.5),
            surrogate_min_r2=0.8,
            surrogate_ensemble_size=3,
            surrogate_stability_min_fraction=2.0 / 3.0,
            construction_fraction=0.15,
            validation_fraction=0.15,
            invariance_min_score=0.9,
            separability_min_score=0.92,
            composition_min_score=0.35,
            composition_min_improvement=0.05,
            high_confidence_composition_score=0.98,
            relevance_min_fraction=0.05,
            invariance_relative_tolerance=0.01,
            n_perturbations=4,
            perturbation_scales=(0.18, 0.35, 0.55),
            max_candidate_pairs=256,
            max_parameterized_candidates=24,
            parameter_search_min_score=0.4,
            parameter_min=0.125,
            parameter_max=8.0,
            parameter_grid_size=9,
            parameter_identity_tolerance=0.05,
            parameter_boundary_tolerance=0.04,
            parameter_min_improvement=0.04,
            max_composition_candidates=512,
            max_separability_partitions=32,
            max_subset_size=3,
            max_composition_depth=3,
            composition_beam_width=32,
            max_generated_features=24,
            max_total_candidates=1024,
            complexity_penalty=0.015,
            exp_input_limit=20.0,
            hidden_layer_sizes=(32, 32),
            max_iter=1000,
        ),
        # endregion
        # region feat_engine: all 33 fields
        feat_engine=FEATEngineConfig(
            enabled=False,
            population_size=24,
            generations=8,
            max_evaluations=240,
            max_depth=3,
            max_bundle_size=4,
            max_generated_features=6,
            max_seed_nodes=96,
            binary_operators=("add", "sub", "mul", "div", "normalized_sub"),
            unary_operators=(
                "square",
                "cube",
                "sqrt_abs",
                "abs",
                "log_abs",
                "reciprocal",
                "exp",
                "sin",
                "cos",
            ),
            construction_fraction=0.2,
            validation_fraction=0.2,
            ridge_alpha=0.001,
            crossover_rate=0.45,
            mutation_rate=0.85,
            min_validation_improvement=0.03,
            max_abs_value=1000000000000.0,
            min_feature_std=1e-10,
            duplicate_correlation=0.9995,
            complexity_tiebreak=0.0001,
            seed_search=False,
            seed_max_terms=3,
            seed_layout="legacy",
            evolution_reserve=0,
            seed_screen_budget=256,
            proxy_model="ridge",
            proxy_max_terms=3,
            proxy_max_complexity=18,
            parameterized_trig_budget=0,
            parameterized_trig_pair_budget=0,
            parameterized_curve_budget=0,
            parameterized_curve_interactions=False,
            parameterized_curve_families=None,
        ),
        # endregion
        max_generated_features=12,
    )


# endregion


# region Expression structure: ordinary expressions, templates, and custom value types
def expression_spec_example():
    """An ordinary expression has no additional constructor fields."""
    from formagp import ExpressionSpec

    return ExpressionSpec()


def template_expression_spec_example():
    """Pass the return value as expression_spec. This example requires columns x1 and x2."""
    from formagp import TemplateExpressionSpec

    return TemplateExpressionSpec(
        combine="f(x1, x2) + p[1]",
        expressions=["f"],
        variable_names=["x1", "x2"],
        parameters={"p": 1},
    )


# endregion


# region Logging configuration and abstract extension points
def logger_spec_example():
    """All TensorBoardLoggerSpec fields. Pass the resulting spec as logger_spec to start logging."""
    from formagp import TensorBoardLoggerSpec

    return TensorBoardLoggerSpec(
        log_dir="logs/run",
        log_interval=1,
        overwrite=False,
    )


# endregion

# region Deprecated constructor aliases retained for compatibility and omitted from build_model
DEPRECATED_PARAMETER_ALIASES = {
    "fractionReplaced": "fraction_replaced",
    "fractionReplacedHof": "fraction_replaced_hof",
    "npop": "population_size",
    "hofMigration": "hof_migration",
    "shouldOptimizeConstants": "should_optimize_constants",
    "weightAddNode": "weight_add_node",
    "weightDeleteNode": "weight_delete_node",
    "weightDoNothing": "weight_do_nothing",
    "weightInsertNode": "weight_insert_node",
    "weightMutateConstant": "weight_mutate_constant",
    "weightMutateOperator": "weight_mutate_operator",
    "weightSwapOperands": "weight_swap_operands",
    "weightRandomize": "weight_randomize",
    "weightSimplify": "weight_simplify",
    "crossoverProbability": "crossover_probability",
    "perturbationFactor": "perturbation_factor",
    "batchSize": "batch_size",
    "warmupMaxsizeBy": "warmup_maxsize_by",
    "useFrequency": "use_frequency",
    "useFrequencyInTournament": "use_frequency_in_tournament",
    "ncyclesperiteration": "ncycles_per_iteration",
}
# endregion


# region Supported parameter combinations and current limits
LOSS_PRESETS = (
    "asymmetric_gaussian_nll",
    "asymmetric_huber",
    "asymmetric_pseudo_huber",
    "asymmetric_student_t_nll",
    "default",
    "gaussian_nll",
    "huber",
    "l1",
    "l2",
    "log_cosh",
    "pseudo_huber",
)
# endregion

# region Exact public method signatures, including rarely used parameters, for reference
PUBLIC_METHOD_SIGNATURES = {
    "fit": "(self, X, y, *, weights=None, sigma=None, sigma_minus=None, sigma_plus=None, variable_names: ArrayLike[str] | None=None, complexity_of_variables: float | list[float] | None=None, feature_affinity: ArrayLike | None=None, X_dimensions: ArrayLike[DimensionVector] | None=None, y_dimensions: DimensionVector | ArrayLike[DimensionVector] | None=None) -> FormaGPRegressor",
    "from_file": "(cls, equation_file: None=None, *, run_directory: PathLike, binary_operators: list[str] | None=None, unary_operators: list[str] | None=None, n_features_in: int | None=None, feature_names_in: ArrayLike[str] | None=None, selection_mask: NDArray[np.bool_] | None=None, nout: int=1, **formagp_kwargs) -> FormaGPRegressor",
    "get_best": "(self, index: int | list[int] | None=None) -> pd.Series | list[pd.Series]",
    "get_equation_file": "(self, i: int | None=None) -> Path",
    "get_hof": "(self, search_output=None) -> pd.DataFrame | list[pd.DataFrame]",
    "get_metadata_routing": "(self)",
    "get_params": "(self, deep=True)",
    "get_pkl_filename": "(self) -> Path",
    "jax": "(self, index=None)",
    "latex": "(self, index: int | list[int] | None=None, precision: int=3) -> str | list[str]",
    "latex_table": "(self, indices: list[int] | None=None, precision: int=3, columns: list[str] | None=None) -> str",
    "predict": "(self, X, index: int | list[int] | None=None) -> ndarray",
    "pytorch": "(self, index=None)",
    "refresh": "(self, run_directory: PathLike | None=None) -> None",
    "score": "(self, X, y, sample_weight=None)",
    "set_fit_request": "(self, *, X_dimensions=UNCHANGED, complexity_of_variables=UNCHANGED, feature_affinity=UNCHANGED, sigma=UNCHANGED, sigma_minus=UNCHANGED, sigma_plus=UNCHANGED, variable_names=UNCHANGED, weights=UNCHANGED, y_dimensions=UNCHANGED)",
    "set_params": "(self, **params)",
    "set_predict_request": "(self, *, index=UNCHANGED)",
    "set_score_request": "(self, *, sample_weight=UNCHANGED)",
    "sympy": "(self, index: int | list[int] | None=None)",
}
# endregion

# region Read-only result attributes, separate from constructor parameters
RESULT_ATTRIBUTES = {
    "equations_": "Equation results as a DataFrame or a list of DataFrames for multiple outputs. It may include equation, loss, complexity, score, and lambda_format.",
    "n_features_in_": "Number of input features. Preprocessing and AFE can involve original or augmented columns. Check this count against the raw and search feature names.",
    "feature_names_in_": "Feature names recorded by the estimator.",
    "display_feature_names_in_": "Feature names used for display.",
    "selection_mask_": "Feature selection mask.",
    "feature_selection_report_": "Selection budget, selected columns and names, group importance, and reuse status on resume. Reports disabled when the option is None.",
    "feature_sampling_report_": "Requested and actual sampling modes, training row count, probabilities, setup time, and fallback reason. Sampling uses training targets only.",
    "nout_": "Number of target outputs.",
    "complexity_of_variables_": "Resolved complexities of variables and generated features.",
    "feature_affinity_": "Global variable replacement matrix used for this fit.",
    "X_dimensions_": "Resolved input dimensions.",
    "y_dimensions_": "Resolved target dimensions.",
    "expression_spec_": "Effective expression spec. Returns ExpressionSpec() when none was supplied.",
    "parent_selection_diagnostic_": "Selection diagnostics for the most recent fit, including configuration, fallback, and per-case counts.",
    "search_stats_": "Backend search statistics for this fit when return_statistics=True. The accepted work records may omit other work.",
    "search_stats_status_": "available/disabled/backend_unavailable/legacy_checkpoint/csv_recovery.",
    "run_id_": "Actual run identifier.",
    "output_directory_": "Actual output root directory.",
    "julia_options_stream_": "Serialized Julia options as a byte array.",
    "julia_state_stream_": "Serialized Julia search state as a byte array.",
    "julia_options_": "Deserialized Julia options. Reading them may reconstruct Julia types.",
    "julia_state_": "Deserialized Julia state. Reading it may reconstruct Julia types.",
    "logger_": "Logger for the run.",
    "equation_file_contents_": "Cached contents of the equation CSV.",
    "show_pickle_warnings_": "Warning control state used when saving checkpoints.",
    "raw_n_features_in_": "Number of original input columns for AFE.",
    "raw_feature_names_in_": "Names of the original inputs for AFE.",
    "augmented_feature_names_": "Augmented feature names after AFE and before final feature selection.",
    "search_feature_names_": "Final search column names actually passed to the backend.",
    "feature_engineering_config_": "Normalized AFE configuration.",
    "feature_engineer_": "Fitted AFE ensemble that can replay the generated features.",
    "feature_engineering_report_": "AFE acceptance, rejection, and use report, including profile_feature_scope and feature_usage.",
    "feature_engineering_engine_reports_": "Reports from each feature generation engine.",
    "engineered_feature_names_": "Accepted generated feature names. Final feature selection or the chosen equation may use only a subset.",
    "engineered_feature_expressions_": "Mapping from each generated feature name to its formula in terms of the original inputs.",
    "engineered_feature_complexities_": "Complexity of generated features after expansion.",
    "engineered_feature_dimensions_": "Dimensions recorded for generated features.",
    "engineered_feature_metadata_": "Generated feature provenance and metadata such as structural_gate and utility_gate.",
    "engineered_feature_bundles_": "Accepted feature bundles.",
    "rnn_gpsr_diagnostics_": "Diagnostics for RNN-GPSR training, lightweight search, feedback, and quality gates.",
    "rnn_gpsr_initialization_report_": "Seed requests, actual insertions, uniqueness, and reasons for shortfalls by profile or population.",
    "equations": "Deprecated attribute that returns equations_ and warns.",
    "raw_julia_state_": "Deprecated attribute that returns julia_state_ and warns.",
    "equation_file_": "Removed legacy attribute. Access raises NotImplementedError.",
}
# endregion

# region Source provenance and coverage baseline
SOURCE_SHA256 = {
    "formagp/feature_sampling.py": "e1557d43e9eebbeb1fa1b6bc4396b440d19db78477aad59b03c5e2f21d4aa952",
    "formagp/rnn_gpsr.py": "23aabea1d740c9dbfb386010e95623de98a535229a1685f5771a3d35a2ed6d69",
    "formagp/feature_selection.py": "df680622de1d411aa134c1b19ce5e39be1b3ecfd7caf386c51d0e60cfd174db8",
    "formagp/migration.py": "45544ad9033197a2cf92ae052fa5d3d842811ad894ca98e921ee57208922a5ac",
    "formagp/semantic.py": "2e2fee2980666d9d2060398fb62aca87f443e555f89ba20fc4089112820b7c4b",
    "formagp/sr.py": "c0a243f1b9f81fcc12c2b5e8836fb686ac844d4e927c1ca6b32a7260df60a97f",
    "formagp/param_groupings.yml": "56b10c1f37bfc0a459de4810997abe32a12fe7bb3ff4f44421010ad1c65341cd",
    "formagp/afe_profile.py": "fa76b2ce3c5f936058fc71b4189b5356c81bb6e96c14f9528f91844e283e4bcb",
    "formagp/operator_generation.py": "e96727ca6ffc1b9b89512dbfd9c10e27a39dad6a76110fb3a0bb0a374bffb110",
    "formagp/feature_engineering.py": "cb8e12873b3819d1d870b714990c57ae1e9296a0e02012f3e6f81d039068ebd8",
    "formagp/mutations.py": "5878193b27868a1bfa25794c68938bf89aad387bf846dd3a714f15c8033f8907",
    "formagp/plugins.py": "acc55cb6879f2e7c13989914441388f4450d57fdecf92af142ea24d1468ac885",
    "formagp/expression_specs.py": "324de76c168742f2ba7a5084e185e4d1b7a67e471a61174b5f62c880671cee3d",
    "formagp/logger_specs.py": "77725e600c15d091904987ddb617ba14d233ff8a2af7a80c0553290bdcaed2ee",
    "formagp/deprecated.py": "fdecd7c93f0b8e8612481ee5f609466b76b0273654de45e48756e6b200bfec89",
    "formagp/exponent_policy.py": "7a92c957360ef28c9dfcd2d95309398468797ed23cd7438ed6467cbf42b01ac5",
    "formagp/_model_selection.py": "f9d7a6c6d208dbf73fe6061d5f4b9670fabb97ad7b0eb673743dbd94361df1e9",
    "formagp/_checkpoint.py": "0bc177b95b096b96c4e6878c77c198786caa98a098b7641fbfb21d6ce94c56c0",
    "formagp/_profile_options.py": "ae3eef3c1c12823eec5dd60049732ecaaea3e174c60b4930fbc7baf945baf563"
}
CONSTRUCTOR_PARAMETER_COUNT = 174
CONSTRUCTOR_PARAMETER_NAMES = (
    "model_selection",
    "model_selection_loss_tolerance",
    "binary_operators",
    "unary_operators",
    "expression_spec",
    "niterations",
    "populations",
    "population_profiles",
    "population_size",
    "max_evals",
    "maxsize",
    "maxdepth",
    "warmup_maxsize_by",
    "timeout_in_seconds",
    "constraints",
    "nested_constraints",
    "exponent_mode",
    "exponent_range",
    "exponent_max_denominator",
    "loss_function",
    "loss_scale",
    "loss_preset",
    "uncertainty_mode",
    "robust_delta",
    "student_nu",
    "complexity_of_operators",
    "complexity_of_constants",
    "complexity_mapping",
    "parsimony",
    "formula_type",
    "mutation_affinity",
    "mutation_affinity_strength",
    "mutation_affinity_exploration",
    "operator_affinity",
    "operator_generation_weights",
    "operator_generation_exploration",
    "search_surrogate_enabled",
    "search_surrogate_model",
    "search_surrogate_warmup_evals",
    "search_surrogate_true_eval_fraction",
    "search_surrogate_exploration_fraction",
    "search_surrogate_uncertainty_scale",
    "search_surrogate_reject_margin",
    "search_surrogate_probe_size",
    "search_surrogate_neighbors",
    "search_surrogate_max_samples",
    "search_surrogate_stages",
    "search_surrogate_parent_mode",
    "search_surrogate_parent_max_samples",
    "search_surrogate_parent_max_bytes",
    "use_frequency",
    "use_frequency_in_tournament",
    "adaptive_parsimony_scaling",
    "alpha",
    "annealing",
    "early_stop_condition",
    "ncycles_per_iteration",
    "fraction_replaced",
    "fraction_replaced_hof",
    "fraction_replaced_guesses",
    "rnn_gpsr_seeding",
    "rnn_gpsr_seed_strategy",
    "rnn_gpsr_diversity_fraction",
    "rnn_gpsr_seed_fraction",
    "rnn_gpsr_candidate_count",
    "rnn_gpsr_proposal_count",
    "rnn_gpsr_populations",
    "rnn_gpsr_population_size",
    "rnn_gpsr_niterations",
    "rnn_gpsr_ncycles_per_iteration",
    "rnn_hidden_size",
    "rnn_cell",
    "rnn_embedding_size",
    "rnn_num_layers",
    "rnn_learning_rate",
    "rnn_weight_decay",
    "rnn_epochs",
    "rnn_patience",
    "rnn_entropy_weight",
    "rnn_validation_fraction",
    "rnn_min_validation_spearman",
    "rnn_top_fraction",
    "rnn_rank_loss_weight",
    "rnn_elite_supervision_weight",
    "rnn_diversity_weight",
    "rnn_length_penalty",
    "rnn_sampling_temperature",
    "rnn_sampling_top_k",
    "rnn_sampling_top_p",
    "rnn_replay_fraction",
    "rnn_gpsr_cycles",
    "rnn_gpsr_rounds",
    "rnn_gpsr_feedback_fraction",
    "rnn_gpsr_quality_gate",
    "rnn_gpsr_maxsize",
    "weight_add_node",
    "weight_insert_node",
    "weight_delete_node",
    "weight_do_nothing",
    "weight_mutate_constant",
    "weight_mutate_operator",
    "weight_mutate_feature",
    "weight_swap_operands",
    "weight_rotate_tree",
    "weight_randomize",
    "weight_simplify",
    "weight_optimize",
    "weight_backsolve",
    "semantic_backprop",
    "weight_semantic_backprop",
    "weight_semantic_crossover",
    "crossover_probability",
    "skip_mutation_failures",
    "migration",
    "hof_migration",
    "migration_policy",
    "migration_intra_profile_weight",
    "migration_inter_profile_weight",
    "topn",
    "should_simplify",
    "should_optimize_constants",
    "child_refinement",
    "optimizer_algorithm",
    "optimizer_nrestarts",
    "optimizer_f_calls_limit",
    "optimize_probability",
    "optimizer_iterations",
    "perturbation_factor",
    "probability_negate_constant",
    "tournament_selection_n",
    "tournament_selection_p",
    "parent_selection",
    "epsilon",
    "epsilon_mode",
    "survival_strategy",
    "parallelism",
    "procs",
    "cluster_manager",
    "heap_size_hint_in_bytes",
    "worker_timeout",
    "worker_imports",
    "batching",
    "batch_size",
    "fast_cycle",
    "turbo",
    "bumper",
    "precision",
    "autodiff_backend",
    "random_state",
    "deterministic",
    "warm_start",
    "guesses",
    "verbosity",
    "update_verbosity",
    "print_precision",
    "progress",
    "return_statistics",
    "logger_spec",
    "input_stream",
    "run_id",
    "output_directory",
    "temp_equation_file",
    "tempdir",
    "delete_tempfiles",
    "update",
    "output_jax_format",
    "output_torch_format",
    "extra_sympy_mappings",
    "extra_torch_mappings",
    "extra_jax_mappings",
    "select_k_features",
    "feature_sampling",
    "auto_feature_engineering",
    "feature_engineering_config",
)
# endregion

if __name__ == "__main__":
    print(
        "FormaGPRegressor frontend API reference. Edit the configuration, then call build_model() and fit_model() explicitly."
    )
    print(
        f"Constructor parameters: {CONSTRUCTOR_PARAMETER_COUNT}. Public methods: {len(PUBLIC_METHOD_SIGNATURES)}."
    )


# region Semantic backpropagation: library building, fitting, and profile inheritance
def semantic_backprop_config_example():
    """Configure semantic_backprop globally or per profile. Fitting uses the actual search column names."""
    return {
        "mutation_strategy": "constant",
        "library": None,
        "library_mode": "extend",
        "library_builder": None,
        "fitter": None,
        "max_library_size": 500,
        "top_k": 10,
        "lambda_": 0.01,
        "max_iter": 10,
    }


# endregion
