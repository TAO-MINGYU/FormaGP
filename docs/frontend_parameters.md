# FormaGPRegressor parameters

Use the [editable Python reference](../examples/FormaGPRegressor_frontend_API.py) to configure a model. The constructor accepts 174 explicit options. An unspecified option can acquire a value when the search starts.

## Constructor

### Expression structure, operators, and search space

| Parameter | Type | Description |
| --- | --- | --- |
| `binary_operators` | `list[str] \| None` | Binary operators. None uses the default operators. |
| `unary_operators` | `list[str] \| None` | Unary operators. None leaves the list unspecified. Use built-in names or Julia function source. |
| `expression_spec` | `AbstractExpressionSpec \| None` | Expression structure. None is equivalent to an ordinary ExpressionSpec(). TemplateExpressionSpec is also supported. |
| `maxsize` | `int` | Maximum expression complexity, evaluated using the current complexity settings. |
| `maxdepth` | `int \| None` | Maximum expression depth. None uses the default rule. |

### Main populations, profiles, and search size

| Parameter | Type | Description |
| --- | --- | --- |
| `niterations` | `int` | Number of main search iterations. |
| `populations` | `int` | Total number of main search populations, independent of the number of individuals per population. |
| `population_profiles` | `Sequence[Mapping[str, Any]] \| None` | List of profiles. Each profile needs a name and share, and the shares must sum to 1. The optional afe flag marks AFE recipients. |
| `population_size` | `int` | Number of individuals in each main population. |
| `ncycles_per_iteration` | `int \| None` | Evolution cycles per population per main iteration. With None, Core determines the count from the time limit. |

### Loss, dimensional policy, and final model selection

| Parameter | Type | Description |
| --- | --- | --- |
| `loss_function` | `str \| None` | The custom loss entry point accepts Julia source and receives the complete expression, dataset, and options. Supports ordinary and template expressions. An optional fourth argument, idx, selects the batch. The function returns a scalar. |
| `loss_scale` | `Literal['log', 'linear']` | Loss scale for model comparison and scoring. The prediction target stays on its original scale. |
| `loss_preset` | `str` | Built-in loss preset. See the [loss functions](loss_functions.md) for allowed values and uncertainty settings. |
| `uncertainty_mode` | `Literal['none', 'symmetry', 'asymmetry']` | Use none for no measurement uncertainty, symmetry with fit(sigma=...), or asymmetry with left and right sigma. |
| `robust_delta` | `float` | Positive threshold for robust losses such as Huber and pseudo-Huber. |
| `student_nu` | `float` | Positive degrees of freedom for Student-t loss. |
| `model_selection` | `Literal['best', 'accuracy', 'score', 'simplicity']` | best considers equations within 1.5 times the minimum training loss. For ordinary unweighted squared error on the log scale, it balances training error against complexity, residual variability and the influence of individual observations. A robust constant update can change the selected equation. Its loss is scored on the original rows. The CSV preserves the raw archive. Save the estimator to replay best. Numerical zeros or missing metadata fall back to the highest eligible score. accuracy minimizes loss. score maximizes score. simplicity selects the least complex equation within the specified training loss gap. |
| `model_selection_loss_tolerance` | `float` | Absolute gap on the native training loss scale for simplicity only. This value is in native loss units, independent of normalized RMSE. The default admits only ties at the best loss. |
| `formula_type` | `Literal['empirical', 'semi_theoretical', 'theoretical']` | empirical applies no hard dimensional rejection, theoretical enforces target units, and semi_theoretical uses C_dim * f. |

### Complexity, structural constraints, and exponent limits

| Parameter | Type | Description |
| --- | --- | --- |
| `parsimony` | `float` | Complexity penalty coefficient. |
| `constraints` | `dict[str, int \| tuple[int, ...]] \| None` | Complexity limits for each operator's operand subtrees. Use -1 for no limit and a tuple matching the operator's arity for multi-argument operators. |
| `exponent_mode` | `Literal['integer', 'fractional', 'rational'] \| None` | Restrict constant exponents of binary ^/pow. None disables this. integer allows integers, fractional allows non-integer rationals, and rational also allows integers. |
| `exponent_range` | `tuple[float, float] \| None` | Closed interval for constrained exponents. With exponent_mode enabled, None resolves to (-4, 4). |
| `exponent_max_denominator` | `int \| None` | Maximum denominator after reduction, from 1 to 256. None defaults to 1 in integer mode and 8 in the other modes. |
| `nested_constraints` | `dict[str, dict[str, int]] \| None` | Limits on operator nesting, for example {"sin": {"sin": 0}}. |
| `complexity_of_operators` | `dict[str, int \| float] \| None` | Complexity for each operator, for example {"sin": 2, "+": 1}. |
| `complexity_of_constants` | `float \| None` | Complexity of constant nodes. None uses the default. |
| `complexity_mapping` | `str \| None` | Julia function source for custom complexity over complete expressions. AFE does not support arbitrary mappings. |
| `warmup_maxsize_by` | `float \| None` | Gradually increase maxsize during the initial portion of the search. None uses the default rule. |
| `use_frequency` | `bool` | Enable adaptive parsimony pressure based on expression complexity frequency in the acceptance rule. |
| `use_frequency_in_tournament` | `bool` | Apply complexity-frequency pressure in tournament selection. |
| `adaptive_parsimony_scaling` | `float` | Scale of frequency-based adaptive parsimony pressure. |
| `should_simplify` | `bool` | Simplify expressions during the search. |

### Mutation, crossover, and affinity

| Parameter | Type | Description |
| --- | --- | --- |
| `weight_add_node` | `float \| None` | Global base mutation weight for adding a node. None leaves the base weight unchanged. |
| `weight_insert_node` | `float \| None` | Global base mutation weight for inserting a node. |
| `weight_delete_node` | `float \| None` | Global base mutation weight for deleting a node. |
| `weight_do_nothing` | `float \| None` | Global base mutation weight for keeping the original expression. |
| `weight_mutate_constant` | `float \| None` | Global base mutation weight for perturbing a constant. |
| `weight_mutate_operator` | `float \| None` | Global base mutation weight for replacing an operator with one of the same arity. |
| `weight_mutate_feature` | `float \| None` | Global base mutation weight for replacing a feature reference. |
| `weight_swap_operands` | `float \| None` | Global base mutation weight for swapping operands. |
| `weight_rotate_tree` | `float \| None` | Global base mutation weight for rotating the expression tree. |
| `weight_randomize` | `float \| None` | Global base mutation weight for randomly rebuilding the expression. |
| `weight_simplify` | `float \| None` | Global base mutation weight for simplification. |
| `weight_optimize` | `float \| None` | Global base mutation weight for constant optimization. |
| `weight_backsolve` | `float \| None` | Global base mutation weight for replacing a subtree via backsolving. |
| `semantic_backprop` | `Mapping[str, Any] \| None` | Semantic backpropagation configuration. None keeps the built-in implementation. See semantic_backprop_config_example. |
| `weight_semantic_backprop` | `float` | Relative weight of semantic backpropagation mutation. Disabled by default. A profile can override it by setting the corresponding field. |
| `weight_semantic_crossover` | `float` | Relative weight of semantic crossover within a crossover event. Disabled by default. |
| `crossover_probability` | `float` | Probability of crossover. |
| `annealing` | `bool` | Enable the default simulated annealing plugin. |
| `alpha` | `float` | Scale of the default simulated annealing acceptance rule. |
| `perturbation_factor` | `float` | Perturbation scale for the default ConstantMutation. |
| `probability_negate_constant` | `float` | Probability of flipping a constant's sign in the default ConstantMutation. |
| `skip_mutation_failures` | `bool` | Skip mutations that fail. |
| `mutation_affinity` | `Literal['family', 'none']` | family uses an operator-family replacement prior and none uses uniform weights. Explicit profile affinity can apply independently. |
| `mutation_affinity_strength` | `float` | Relative weight for built-in same-family operator replacements. It must be positive. |
| `mutation_affinity_exploration` | `float` | Uniform exploration fraction when mixing weights for valid replacement targets, in [0, 1]. |
| `operator_affinity` | `Mapping[int, ArrayLike] \| None` | Global operator replacement matrices keyed by arity. Rows are source operators and columns are targets, in configured order. |
| `operator_generation_weights` | `Mapping[int, ArrayLike] \| None` | New-node operator weights keyed by arity, in configured operator order. Unspecified arities stay uniform. |
| `operator_generation_exploration` | `float` | Fraction of uniform exploration when new-node weights are enabled, in [0, 1]. A profile can override it independently. |

### Parent selection, lexicase, and population survival

| Parameter | Type | Description |
| --- | --- | --- |
| `tournament_selection_n` | `int` | Candidate count for tournaments. Also used in the fallback when lexicase cannot evaluate individual cases. |
| `tournament_selection_p` | `float` | Probability parameter for rank-based tournament selection. |
| `parent_selection` | `Literal['tournament', 'epsilon_lexicase']` | Parent selection strategy, epsilon_lexicase or tournament. |
| `epsilon` | `float \| None` | Lexicase tolerance. None derives it from epsilon_mode and the data. |
| `epsilon_mode` | `Literal['mad', 'mad_population', 'absolute', 'relative']` | mad uses dynamic candidate MAD, mad_population uses population MAD, absolute uses absolute tolerance, and relative uses relative tolerance. |
| `survival_strategy` | `Literal['regularized_evolution', 'age_fitness_pareto']` | Population survival strategy, age_fitness_pareto or regularized_evolution. CAF has been removed. |

### Constant optimization and parent-offspring competition

| Parameter | Type | Description |
| --- | --- | --- |
| `optimizer_algorithm` | `Literal['BFGS', 'NelderMead', 'LinearBFGS', 'LeastSquaresBFGS', 'FrontierLeastSquaresBFGS']` | Choose BFGS, NelderMead, LinearBFGS, or LeastSquaresBFGS (least squares on native residuals). FrontierLeastSquaresBFGS also performs bounded constant refinement of frontier members on the full training set, changing the search trajectory. |
| `optimizer_nrestarts` | `int` | Number of additional random restarts for constant optimization. |
| `optimizer_f_calls_limit` | `int \| None` | Function evaluation limit for constant optimization. None uses the default. |
| `optimize_probability` | `float` | Probability of running constant optimization. |
| `optimizer_iterations` | `int` | Iteration budget for constant optimization. |
| `should_optimize_constants` | `bool` | Enable constant optimization. This also affects some refinement and semi-theoretical dimensional paths. |
| `child_refinement` | `Literal['none', 'safe', 'thorough']` | Offspring refinement before the evolutionary acceptance gate. none preserves the original evaluation and optimization order, safe bounds refinement, and thorough uses the configured optimization budget. |

### Population migration, HOF, and seed injection

| Parameter | Type | Description |
| --- | --- | --- |
| `fraction_replaced` | `float` | Replacement fraction for ordinary population migration. The actual replacement count is sampled. |
| `fraction_replaced_hof` | `float` | Replacement fraction for migration from the global HOF/Pareto frontier. |
| `fraction_replaced_guesses` | `float` | Replacement fraction for subsequent injection of user guesses. |
| `migration` | `bool` | Ordinary population migration first chooses a within-profile or cross-profile channel using the weights below, then selects a source population. |
| `hof_migration` | `bool` | Enable injection of individuals from the shared HOF/Pareto frontier. |
| `migration_policy` | `Literal['best_only', 'best_plus_novelty']` | best_only favors top candidates and best_plus_novelty also prioritizes new structures. Both enforce the recipient's hard feature scope. |
| `migration_intra_profile_weight` | `float` | Relative weight for migration within a profile. The two channels share the ordinary migration budget. |
| `migration_inter_profile_weight` | `float` | Relative weight for migration between profiles. Set this to zero to disable the channel. |
| `topn` | `int` | Number of top candidates each population keeps for migration. |

### Data preprocessing and the AFE switch

| Parameter | Type | Description |
| --- | --- | --- |
| `select_k_features` | `int \| None` | Keep exactly k original or AFE-augmented columns in their original order for evolution. None disables feature selection. The grouped-importance selection proxy uses at most 4096 rows. The search keeps all rows and the original target. k must be a positive integer no larger than the available column count. Resuming reuses the mask. Refit if k changes. Clean, denoise, or resample your data before calling fit. |
| `feature_sampling` | `Literal['uniform', 'relevance', 'relevance_adaptive']` | Variable sampling. uniform preserves uniform sampling. relevance uses a training-set distance association prior and keeps all search input columns. relevance uses up to 256 rows with positive weights per output and retains 50% uniform probability mass. Non-uniform weights use a separate weighted empirical kernel. relevance_adaptive is experimental and retains 10% to 50% uniform mass. Check the reported mode and effective row count. |
| `auto_feature_engineering` | `bool` | Enable frontend AFE. Supply a bool. |
| `feature_engineering_config` | `FeatureEngineeringConfig \| dict[str, Any] \| None` | AFE configuration object or nested dictionary. Required when AFE is enabled. All nested fields are documented below. |

### Stopping conditions

| Parameter | Type | Description |
| --- | --- | --- |
| `max_evals` | `int \| None` | Backend expression-evaluation budget. None leaves this condition unset. The budget excludes some frontend AFE work. |
| `timeout_in_seconds` | `float \| None` | Backend search timeout in seconds. None leaves this condition unset. |
| `early_stop_condition` | `float \| str \| None` | Early stopping condition, either a numeric loss threshold or the source of a Julia predicate. |

### Parallel execution, performance, and search surrogates

| Parameter | Type | Description |
| --- | --- | --- |
| `parallelism` | `Literal['serial', 'multithreading', 'multiprocessing'] \| None` | serial, multithreading, or multiprocessing. None selects the automatic default. Check the effective CPU allocation before a full run. |
| `procs` | `int \| None` | Number of multiprocessing workers. Julia's thread count is configured separately. |
| `cluster_manager` | `Literal['slurm', 'pbs', 'lsf', 'sge', 'qrsh', 'scyld', 'htc'] \| None` | Multiprocessing cluster manager. Leave as None on a single machine. |
| `heap_size_hint_in_bytes` | `int \| None` | Heap-size hint for Julia workers, in bytes. Workers may exceed this hint. |
| `worker_timeout` | `float \| None` | Multiprocessing worker startup timeout in seconds. None uses the default. |
| `worker_imports` | `list[str] \| None` | Modules to import on Julia workers. |
| `batching` | `bool \| Literal['auto']` | auto subsamples large datasets. True and False allow explicit control. |
| `batch_size` | `int \| None` | Number of rows in the subsample. None uses a default based on dataset size. |
| `precision` | `Literal[16, 32, 64]` | Search precision in bits, 16, 32, or 64. Some features require Float32 or Float64. |
| `fast_cycle` | `bool` | Enable the fast evolution cycle. |
| `turbo` | `bool` | Enable vectorized backend evaluation when the operators and numeric types support it. |
| `bumper` | `bool` | Enable Bumper-based evaluation in the backend. |
| `autodiff_backend` | `Literal['Zygote', 'Mooncake', 'Enzyme'] \| None` | Automatic differentiation backend for constant optimization. None uses the default path. Numeric types, operators, and exponent constraints affect availability. |
| `search_surrogate_enabled` | `bool` | Enable the backend surrogate gate for candidate evaluation. This gate is independent of the frontend AFE surrogate_engine. |
| `search_surrogate_model` | `Literal['knn']` | knn is currently the only supported surrogate. |
| `search_surrogate_warmup_evals` | `int` | Number of exact evaluations to collect before enabling the surrogate gate. |
| `search_surrogate_true_eval_fraction` | `float` | Target fraction of exact evaluations in the candidate stream handled by the surrogate. The overall fraction of program work can differ. |
| `search_surrogate_exploration_fraction` | `float` | Exploration fraction reserved for exact evaluations by the surrogate gate. |
| `search_surrogate_uncertainty_scale` | `float` | Surrogate uncertainty compensation coefficient. |
| `search_surrogate_reject_margin` | `float` | Cost gap required for the surrogate to reject a candidate. |
| `search_surrogate_probe_size` | `int` | Maximum number of observation probes used in candidate descriptors. |
| `search_surrogate_neighbors` | `int` | Number of KNN neighbors. |
| `search_surrogate_max_samples` | `int` | Maximum number of exact observations retained by the surrogate. |
| `search_surrogate_stages` | `Sequence[str]` | offspring gates candidates and parent scores parents on the current data. With the main switch enabled, ("refinement",) enables exact offspring-expression refinement reuse on its own. Supply a Sequence[str] containing each stage at most once. |
| `search_surrogate_parent_mode` | `Literal['current_surrogate', 'current_exact']` | current_surrogate ranks parents approximately and evaluates the selected parents exactly. current_exact is the comparison baseline. tournament uses scalar cost. epsilon_lexicase uses the complete per-sample loss vector. Approximate and exact rankings may differ. This option applies only when the parent stage is enabled. |
| `search_surrogate_parent_max_samples` | `int` | Separate limits for the exact training sample count per parent model and for its scoring-request FIFO. |
| `search_surrogate_parent_max_bytes` | `int` | Limit on the total payload of a parent model's persistent arrays, including training arrays and retained prediction descriptors. This limit excludes the exact per-case cache for the active population and covers only part of process memory. |

### Randomness, search state reuse, and user-provided seeds

| Parameter | Type | Description |
| --- | --- | --- |
| `random_state` | `int \| np.random.RandomState \| None` | Random seed or a NumPy RandomState. |
| `deterministic` | `bool` | Require deterministic execution. Use serial mode and an explicit seed. |
| `warm_start` | `bool` | Resume an existing main search state. Currently unavailable with AFE. |
| `guesses` | `list[str] \| list[list[str]] \| list[dict[str, str]] \| list[list[dict[str, str]]] \| list[AnyValue] \| list[list[AnyValue]] \| None` | User-supplied seed expressions. Supports strings for ordinary expressions, template dictionaries, Julia objects, and nested structures for multiple outputs. |

### RNN-GPSR seeding and neural feedback

| Parameter | Type | Description |
| --- | --- | --- |
| `rnn_gpsr_seeding` | `bool` | Enable seeding with an RNN, a lightweight GPSR search, and elite feedback. Requires the optional torch dependency. |
| `rnn_gpsr_seed_strategy` | `str` | Initialization strategy. profile_diverse allocates a shared budget by profile, preserves constants, and deduplicates. legacy reproduces the earlier path. |
| `rnn_gpsr_diversity_fraction` | `float` | Fraction of profile_diverse seeds reserved for structural diversity. With 0, select by cost and deduplicate. |
| `rnn_gpsr_seed_fraction` | `float` | Seed fraction relative to the full initial population. The new strategy treats this as a cap and retains random members if too few valid unique seeds are available. |
| `rnn_gpsr_candidate_count` | `int` | Number of bootstrap-round candidates, scored using the true backend objective. The new strategy shares the total budget across profiles. |
| `rnn_gpsr_proposal_count` | `int` | Number of expression candidates requested from the RNN each round. |
| `rnn_gpsr_populations` | `int` | Number of independent lightweight GPSR populations per round. |
| `rnn_gpsr_population_size` | `int` | Number of individuals in each lightweight GPSR population. |
| `rnn_gpsr_niterations` | `int` | Number of lightweight GPSR iterations per round. |
| `rnn_gpsr_ncycles_per_iteration` | `int \| None` | Evolution cycles per lightweight GPSR iteration. None uses the backward-compatible default. |
| `rnn_gpsr_cycles` | `int \| None` | Deprecated alias for rnn_gpsr_ncycles_per_iteration. If both are provided, their values must agree. |
| `rnn_gpsr_rounds` | `int` | Number of alternating rounds of RNN generation, GPSR, and feedback. |
| `rnn_gpsr_feedback_fraction` | `float` | Fraction of lightweight GPSR elites used for feedback each round. |
| `rnn_gpsr_quality_gate` | `bool` | Evaluate a random control. legacy compares entire groups. The new strategy retains candidates jointly and protects control group quality. |
| `rnn_gpsr_maxsize` | `int \| None` | Maximum expression complexity for lightweight GPSR. None derives the limit from the main search and the defaults. |
| `rnn_hidden_size` | `int` | RNN hidden state width. |
| `rnn_cell` | `Literal['lstm', 'gru']` | Recurrent cell type, lstm or gru. |
| `rnn_embedding_size` | `int` | Expression token embedding dimension. |
| `rnn_num_layers` | `int` | Number of RNN layers. |
| `rnn_learning_rate` | `float` | Learning rate for the RNN's AdamW optimizer. |
| `rnn_weight_decay` | `float` | Weight decay for the RNN's AdamW optimizer. |
| `rnn_epochs` | `int` | Maximum number of training epochs per round. |
| `rnn_patience` | `int` | Early stopping patience when validation performance stops improving. |
| `rnn_entropy_weight` | `float` | Entropy regularization weight for the generation distribution. |
| `rnn_validation_fraction` | `float` | Holdout fraction for validating neural ranking. |
| `rnn_min_validation_spearman` | `float` | Minimum holdout Spearman correlation required before using neural ranking. |
| `rnn_top_fraction` | `float` | Top fraction of expressions used for training and feedback. |
| `rnn_rank_loss_weight` | `float` | Weight of the pairwise ranking loss. |
| `rnn_elite_supervision_weight` | `float` | Weight of the supervised loss on elite expressions. |
| `rnn_diversity_weight` | `float` | Diversity regularization weight for generated expressions. |
| `rnn_length_penalty` | `float` | Length penalty when ranking RNN proposals. |
| `rnn_sampling_temperature` | `float` | RNN sampling temperature. |
| `rnn_sampling_top_k` | `int` | Number of top tokens retained during sampling. Use 0 to disable top-k filtering. |
| `rnn_sampling_top_p` | `float` | Cumulative probability threshold for nucleus sampling. Use 1 to disable this filter. |
| `rnn_replay_fraction` | `float` | Fraction of proposals each round reserved for known high-quality training expressions, also called elite replay. |

### Progress, logging, and display

| Parameter | Type | Description |
| --- | --- | --- |
| `verbosity` | `int` | Verbosity of search output. |
| `update_verbosity` | `int \| None` | Output verbosity for dependency installation and updates. None uses the default. |
| `print_precision` | `int` | Significant digits to display. Computation keeps its configured precision. |
| `progress` | `bool` | Show progress. |
| `return_statistics` | `bool` | Collect phase timings, the stopping reason, and accepted work records for this search. fit still returns the model. Disabled by default. Older Core versions can continue searching. search_stats_status_ reports that statistics are unavailable. |
| `logger_spec` | `AbstractLoggerSpec \| None` | Logger specification, such as TensorBoardLoggerSpec. |
| `input_stream` | `str` | Julia input stream, such as stdin or devnull. |

### Dependencies and temporary files

| Parameter | Type | Description |
| --- | --- | --- |
| `temp_equation_file` | `bool` | Write this run's results to a temporary directory. |
| `tempdir` | `str \| None` | Parent directory for the temporary directory. |
| `delete_tempfiles` | `bool` | Clean up internal temporary files. |
| `update` | `bool` | Update Julia dependencies before the run. |

### Output paths and export configuration

| Parameter | Type | Description |
| --- | --- | --- |
| `output_directory` | `str \| None` | Output root directory. None resolves to outputs. |
| `run_id` | `str \| None` | Run identifier for the output directory. None generates it automatically. |
| `output_jax_format` | `bool` | Precompute the JAX export column in equations_. |
| `output_torch_format` | `bool` | Precompute the PyTorch export column in equations_. |
| `extra_sympy_mappings` | `dict[str, Callable] \| None` | Map custom Julia operator names to Python or SymPy callables. |
| `extra_torch_mappings` | `dict[Callable, Callable] \| None` | Map custom SymPy callables to torch callables. |
| `extra_jax_mappings` | `dict[Callable, str] \| None` | Map custom SymPy callables to JAX function name strings. |

## Feature engineering

The two engines share a combined feature limit. Configure each engine through the corresponding field of `FeatureEngineeringConfig`.

### Surrogate engine

| Parameter | Type | Description |
| --- | --- | --- |
| `enabled` | `bool` | Enable this feature generation engine. |
| `candidate_operators` | `tuple[CandidateOperator, ...]` | Test sub, add, mul and div for symmetry. |
| `composition_operators` | `tuple[CompositionOperator, ...]` | Set of composition operators. An empty tuple uses the engine's default family. See [automatic feature engineering](automatic_feature_engineering.md). |
| `candidate_unary_operators` | `tuple[UnaryOperator, ...]` | Candidate unary transformations enabled by this tuple. |
| `enable_pairwise_symmetry` | `bool` | Pairwise symmetry candidates. |
| `enable_unary_composition` | `bool` | Unary composition candidates. |
| `enable_recursive_composition` | `bool` | Bounded recursive feature composition. |
| `enable_separability` | `bool` | Separability candidates. |
| `enable_parameterized_symmetry` | `bool` | Symmetry candidates with a scale parameter. |
| `enable_power_composition` | `bool` | Constant-power composition candidates, subject to the global exponent policy. |
| `enable_structural_basis` | `bool` | Structural basis candidates. |
| `enable_anti_invariance` | `bool` | Anti-invariance candidates. |
| `enable_gradient_probes` | `bool` | Gradient probes for structural checks. |
| `enable_structural_unary_basis` | `bool` | Structural unary basis. |
| `enable_elementary_symmetric_basis` | `bool` | Basic symmetric polynomial basis. |
| `enable_dimensionless_basis` | `bool` | Dimensionless composition basis. |
| `enable_permutation_basis` | `bool` | Permutation-symmetric basis. |
| `gradient_min_score` | `float` | Minimum score for gradient-based structural candidates. |
| `gradient_step_fraction` | `float` | Relative perturbation step size for gradient probes. |
| `max_gradient_pairs` | `int` | Maximum number of variable pairs used by gradient probes. |
| `max_structural_candidates` | `int` | Maximum number of structural candidates. |
| `structural_min_score` | `float` | Minimum score for structural candidates. |
| `power_exponents` | `tuple[float, ...]` | Set of candidate constant powers for AFE. |
| `surrogate_min_r2` | `float` | Minimum R² for a surrogate model to contribute structural evidence. |
| `surrogate_ensemble_size` | `int` | Size of the surrogate ensemble. |
| `surrogate_stability_min_fraction` | `float` | Fraction of the surrogates that must consistently support the structural evidence. |
| `construction_fraction` | `float` | Data fraction used to construct and screen features. |
| `validation_fraction` | `float` | Data fraction held out for validation. |
| `invariance_min_score` | `float` | Minimum score for invariance evidence. |
| `separability_min_score` | `float` | Minimum score for separability evidence. |
| `composition_min_score` | `float` | Minimum score for composition candidates. |
| `composition_min_improvement` | `float` | Minimum improvement for composition candidates. |
| `high_confidence_composition_score` | `float` | Score threshold for high-confidence compositions. |
| `relevance_min_fraction` | `float` | Minimum input relevance fraction. |
| `invariance_relative_tolerance` | `float` | Relative tolerance for detecting invariance. |
| `n_perturbations` | `int` | Number of perturbations per structural test. |
| `perturbation_scales` | `tuple[float, ...]` | Set of perturbation scales for structural tests. |
| `max_candidate_pairs` | `int` | Maximum number of ordinary variable-pair candidates. |
| `max_parameterized_candidates` | `int` | Maximum number of parameterized structural candidates. |
| `parameter_search_min_score` | `float` | Minimum evidence score required to search for a scale parameter. |
| `parameter_min` | `float` | Lower bound for the scale parameter search. |
| `parameter_max` | `float` | Upper bound for the scale parameter search. |
| `parameter_grid_size` | `int` | Initial grid size for the scale parameter search. |
| `parameter_identity_tolerance` | `float` | Tolerance for treating a parameter value as effectively the identity. |
| `parameter_boundary_tolerance` | `float` | Tolerance for detecting a scale parameter near a search boundary. |
| `parameter_min_improvement` | `float` | Minimum improvement required to accept a parameterized candidate. |
| `max_composition_candidates` | `int` | Maximum number of composition candidates. |
| `max_separability_partitions` | `int` | Maximum number of separability partitions. |
| `max_subset_size` | `int` | Maximum size of a candidate variable subset. |
| `max_composition_depth` | `int` | Maximum feature composition depth. |
| `composition_beam_width` | `int` | Beam width for recursive composition. |
| `max_generated_features` | `int` | Maximum number of features generated by this engine. The top-level configuration also applies a combined limit. |
| `max_total_candidates` | `int` | Total candidate budget shared within this engine. |
| `complexity_penalty` | `float` | Feature complexity penalty. |
| `exp_input_limit` | `float` | Limit on input magnitude for exponential function candidates. |
| `hidden_layer_sizes` | `tuple[int, ...]` | Hidden layer sizes for MLP surrogates. |
| `max_iter` | `int` | Maximum number of training iterations for MLP surrogates. |

### FEAT engine

| Parameter | Type | Description |
| --- | --- | --- |
| `enabled` | `bool` | Enable this feature generation engine. |
| `population_size` | `int` | Population size for FEAT feature expressions, independent of the main FormaGP populations. |
| `generations` | `int` | Number of FEAT generations. |
| `max_evaluations` | `int` | FEAT candidate evaluation limit, independent of backend max_evals. |
| `max_depth` | `int` | Maximum depth of a FEAT feature expression. |
| `max_bundle_size` | `int` | Maximum number of features in each FEAT bundle. |
| `max_generated_features` | `int` | Maximum number of features generated by this engine. The top-level configuration also applies a combined limit. |
| `max_seed_nodes` | `int` | Maximum number of initial FEAT candidate nodes. |
| `binary_operators` | `tuple[CandidateOperator, ...]` | Binary operators for FEAT feature generation, configured separately from binary_operators for the main search. |
| `unary_operators` | `tuple[UnaryOperator, ...]` | Unary operators for FEAT feature generation, configured separately from unary_operators for the main search. |
| `construction_fraction` | `float` | Data fraction used to construct and screen features. |
| `validation_fraction` | `float` | Data fraction held out for validation. |
| `ridge_alpha` | `float` | Ridge regularization strength for scoring FEAT bundles. |
| `crossover_rate` | `float` | Crossover rate within FEAT. |
| `mutation_rate` | `float` | Mutation rate within FEAT. |
| `min_validation_improvement` | `float` | Minimum validation improvement required to accept a FEAT bundle. |
| `max_abs_value` | `float` | Maximum absolute feature value. |
| `min_feature_std` | `float` | Minimum feature standard deviation, used to screen out nearly constant features. |
| `duplicate_correlation` | `float` | Correlation threshold for identifying duplicate features. |
| `seed_search` | `bool` | Use accepted generated features to propose a sparse starting expression. |
| `seed_max_terms` | `int` | Limit the number of terms in the starting expression. |
| `seed_layout` | `str` | Choose a layout for the initial feature library. See [AFE profiles](afe_profiles.md). |
| `evolution_reserve` | `int` | Reserve evaluations for evolution after initializing the feature library. |
| `seed_screen_budget` | `int` | Limit the product candidates considered by the screened layout. |
| `proxy_model` | `str` | Score feature bundles with `ridge` or `sparse_affine`. |
| `proxy_max_terms` | `int` | Limit the number of terms in the sparse affine model. |
| `proxy_max_complexity` | `int` | Limit the complexity of the sparse affine model. |
| `parameterized_trig_budget` | `int` | Set the budget for fitting individual periodic features. Zero disables this step. |
| `parameterized_trig_pair_budget` | `int` | Set the separate budget for fitting paired periodic features. Zero disables this step. |
| `parameterized_curve_budget` | `int` | Set a nonnegative integer budget for fitting curves. Zero disables this step. |
| `parameterized_curve_interactions` | `bool` | Allow fitted curves to interact with other features during candidate generation. |
| `parameterized_curve_families` | `tuple[str, ...] \| None` | Set ("log_abs",) to enable translated logarithms. The corresponding FEAT unary operator must also be enabled. |
| `complexity_tiebreak` | `float` | Complexity tie-breaker for candidates with nearly equal scores. |

## Fitting

Pass the following inputs to `fit`.

| Input | Description |
| --- | --- |
| `X` | NumPy array or DataFrame of shape (n_samples, n_features). |
| `y` | Shape (n_samples,) or (n_samples, n_outputs) for multi-output targets. |
| `weights` | Nonnegative observation weights shaped like y. Use weights or measurement uncertainty exclusively. |
| `sigma` | Positive measurement uncertainties for symmetry. |
| `sigma_minus` | Positive lower-side widths for asymmetry. |
| `sigma_plus` | Positive upper-side widths for asymmetry. Supply them with sigma_minus. |
| `variable_names` | Original input column names, in X order. |
| `complexity_of_variables` | A scalar applies to every input. A list follows the original X column order. |
| `feature_affinity` | Global square matrix of replacement weights. See the profile notes for column rules. |
| `X_dimensions` | Seven-component dimension vector or mapping for each original input column, used by formula_type. |
| `y_dimensions` | Target dimensions for formula_type, one set per target for multi-output fits. |

## Parameter combinations

- A custom `loss_function` requires `loss_preset="default"`. For Gaussian likelihoods use symmetric uncertainty. For asymmetric likelihoods supply both lower and upper widths. Choose a linear loss scale when the loss can be negative.
- Supply either `weights` or uncertainties. Use `sigma` for symmetric errors and both `sigma_minus` and `sigma_plus` for asymmetric errors.
- Set `exponent_mode` and include a power operator before configuring exponent constraints. See [exponent policies](exponent_policy.md).
- For repeatable searches use serial execution, `deterministic=True` and a fixed `random_state`. Set the Julia thread count before importing the package.
- The two migration weights divide the ordinary migration budget. Zero disables a channel. If only one channel has a source, that channel receives the available budget.
- For multiple outputs, equation file numbers start at 1. Use the equation row index to select a specific model.

Run the following calls individually with a fitted `model`, new data and the required optional dependencies.

## Inspect and export a fitted model

```python
model.get_params(deep=True)
model.set_params(niterations=200, maxsize=35)
model.predict(X=X_new, index=None)
model.score(X=X_test, y=y_test, sample_weight=None)
model.get_best(index=None)
model.sympy(index=None)
model.latex(index=None, precision=3)
model.jax(index=None)
model.pytorch(index=None)
model.latex_table(indices=None, precision=3, columns=None)
model.refresh(run_directory=None)
model.get_hof(search_output=None)
model.get_equation_file(i=None)
model.get_pkl_filename()

from formagp import FormaGPRegressor
restored = FormaGPRegressor.from_file(
    equation_file=None,
    run_directory="outputs/your_run_id",
    binary_operators=None,
    unary_operators=None,
    n_features_in=None,
    feature_names_in=None,
    selection_mask=None,
    nout=1,
)
```

## Metadata routing with scikit-learn

```python
from sklearn import set_config
from sklearn.utils.metadata_routing import UNCHANGED
set_config(enable_metadata_routing=True)
model.get_metadata_routing()
model.set_fit_request(
    X_dimensions=UNCHANGED,
    complexity_of_variables=UNCHANGED,
    feature_affinity=UNCHANGED,
    sigma=UNCHANGED,
    sigma_minus=UNCHANGED,
    sigma_plus=UNCHANGED,
    variable_names=UNCHANGED,
    weights=UNCHANGED,
    y_dimensions=UNCHANGED,
)
model.set_predict_request(index=UNCHANGED)
model.set_score_request(sample_weight=UNCHANGED)
```
