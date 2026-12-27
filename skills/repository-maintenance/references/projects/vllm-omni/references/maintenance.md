# Personal daily selection and bounded maintenance audit

The repository-owned review skill remains canonical. This supplement covers the
explicitly configured personal daily queue and records bounded source inspection;
it does not authorize upstream reviews, labels, merges, or code changes.

## Selection contract

For the explicitly configured daily brief, follow the [shared personal label/new-head contract](../../../daily-label-queue.md)
with repository `vllm-project/vllm-omni`. Preserve coverage across all completed
review heads and policies, including ancestry or commit-set analysis after history
rewrites. A previously covered ancestor can differ from every recorded head;
comparing only with the latest completed head is insufficient after a rewind or
branch switch. Keep the last reviewed head and earlier coverage needed to prove
the delta; unresolved history is unknown.

Validate delivered repository identities as owner/name and compare them
case-insensitively; malformed identities are unknown, not another repository.
See `tests/test_omni_daily.py` for executable normalized snapshots.

## Bounded audit, 2026-12-28 Asia/Shanghai

The [previous pin to audited main comparison](https://github.com/vllm-project/vllm-omni/compare/1f40690aa411ebf8aa9a84cbadc04b87c9c7676f...1e05acbfd6048191cfbb8e135302a798a09850fe)
reports 200 commits ahead, none behind; the API file list is capped at 300.
This pass sampled the following four merged changes, not all 200.

- **Trace implementation ownership before scoring.** [#12686](https://github.com/vllm-project/vllm-omni/pull/12686)
  adds the mandatory production-diff
  [boundary reference](https://github.com/vllm-project/vllm-omni/blob/1e05acbfd6048191cfbb8e135302a798a09850fe/.claude/skills/review-pr/references/checks/implementation-boundaries.md)
  to the [canonical review skill](https://github.com/vllm-project/vllm-omni/blob/1e05acbfd6048191cfbb8e135302a798a09850fe/.claude/skills/review-pr/SKILL.md).
  For an accelerator-specific fused kernel bundled with portable host work,
  trace the selected and fallback consumers before calling it a portability
  defect. The updated [score reference](https://github.com/vllm-project/vllm-omni/blob/1e05acbfd6048191cfbb8e135302a798a09850fe/.claude/skills/review-pr/references/checks/review-score.md)
  distinguishes confirmed contract breaks from justified specialization,
  and counts one cause only once. Load the actual target-tree references;
  a score is still advisory and only on request.
- **Separate the published PR head from local author work.**
  [#12122](https://github.com/vllm-project/vllm-omni/pull/12122) adds
  [author readiness guidance](https://github.com/vllm-project/vllm-omni/blob/1e05acbfd6048191cfbb8e135302a798a09850fe/.claude/skills/precheck-pr/references/review-readiness.md).
  A local self-review draft cannot establish readiness of a different
  published head; recheck the target and head before recommending re-review.
  Use author precheck, not independent review, for this request type.
- **An upgrade image's import compatibility is not device qualification.**
  [#12418](https://github.com/vllm-project/vllm-omni/pull/12418) aligns main
  with vLLM 0.36.0. The
  [NPU image installer](https://github.com/vllm-project/vllm-omni/blob/41a7bb9b387121555e34ec764d1bdcc6474eab35/docker/install_npu_vllm.sh)
  pins a core source revision and patches Ascend version guards;
  [the check](https://github.com/vllm-project/vllm-omni/blob/41a7bb9b387121555e34ec764d1bdcc6474eab35/docker/check_npu_vllm.py)
  validates installed/imported version and required planner functions.
  [CPU tests](https://github.com/vllm-project/vllm-omni/blob/41a7bb9b387121555e34ec764d1bdcc6474eab35/tests/buildkite/test_npu_vllm.py)
  reject version/planner mismatches and exercise guard-patch idempotence.
  These do not establish successful NPU inference; require actual matching
  image and backend evidence for that claim.
- **A demoted test needs its destination and selector verified.**
  [#13103](https://github.com/vllm-project/vllm-omni/pull/13103) adds a
  [two-H100 Weekly selection](https://github.com/vllm-project/vllm-omni/blob/1e05acbfd6048191cfbb8e135302a798a09850fe/.buildkite/cuda/test-weekly.yml)
  for slow Qwen3-Omni cases, while the
  [AMD Nightly selection](https://github.com/vllm-project/vllm-omni/blob/1e05acbfd6048191cfbb8e135302a798a09850fe/.buildkite/amd/test-amd-nightly.yml)
  changes its expected counts and AITER smoke node IDs. Verify the old
  case's effective replacement, marker, model/backend and cadence, not
  just fewer jobs or matching aggregate counts. A collect-only test does
  not prove device execution or unchanged coverage.

Public refs checked: [v0.36.0rc1](https://github.com/vllm-project/vllm-omni/releases/tag/v0.36.0rc1)
points to the #12418 merge; [v0.35.0rc1](https://github.com/vllm-project/vllm-omni/releases/tag/v0.35.0rc1)
and [v0.34.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0)
remain separate tags. The latest-release API was unavailable; no stable
release or wheel publication is inferred from a tag or main-tree change.
No upstream tests, accelerator runs, or new adjudicated cases were executed.

## Bounded audit, 2026-12-21 Asia/Shanghai

The [previous pin to main comparison](https://github.com/vllm-project/vllm-omni/compare/679f2c71958c0988f610b3aa2f137d2341b175b7...1f40690aa411ebf8aa9a84cbadc04b87c9c7676f)
is 187 commits ahead, none behind. This audit sampled two merged changes.
At the new pin, [the canonical review skill](https://github.com/vllm-project/vllm-omni/blob/1f40690aa411ebf8aa9a84cbadc04b87c9c7676f/.claude/skills/review-pr/SKILL.md)
names `check_forbidden_api.py` rather than `check_torch_cuda.py`;
`AGENTS.md` is unchanged. Keep loading the target tree's skill.

- **Green PR lint is not a clean-tree audit.** In [#11464](https://github.com/vllm-project/vllm-omni/pull/11464), [the PR workflow](https://github.com/vllm-project/vllm-omni/blob/9ca49bcf22d7b9c77691ce817d5e1f4d26177338/.github/workflows/pre-commit.yml#L31-L76)
  checks the range from the merge commit's first parent through that commit;
  shared Buildkite changes have an explicit full-pipeline validation branch.
  When a patch changes a hook, exception, or shared CI input, inspect the
  matching scope and regression tests, and say which check actually ran.
- **Test both fresh and shared VAE cache cursors.** [#12512](https://github.com/vllm-project/vllm-omni/pull/12512)
  replaces mutable default cursors on five resample paths without breaking
  explicit caller-owned cursors. The [CPU regression](https://github.com/vllm-project/vllm-omni/blob/051250786940060c9380487fb9bfcb8ee6ad1d90/tests/diffusion/test_vae_feat_idx.py)
  interleaves instances with fresh cache lists, then passes one shared cursor
  through two layers and checks both slots. An end-to-end single request
  alone does not test cross-call cursor isolation.

These are main-tree source observations. The checked 0.35 tag is still
[v0.35.0rc1](https://github.com/vllm-project/vllm-omni/releases/tag/v0.35.0rc1);
[v0.34.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0)
is the stable comparison. No upstream test, device benchmark, or release
artifact verification was performed.

## Bounded audit, 2026-12-14 Asia/Shanghai

Compared [the previous pin to current main](https://github.com/vllm-project/vllm-omni/compare/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4...679f2c71958c0988f610b3aa2f137d2341b175b7):
191 commits ahead, none behind. The [canonical review entrypoint](https://github.com/vllm-project/vllm-omni/blob/679f2c71958c0988f610b3aa2f137d2341b175b7/.claude/skills/review-pr/SKILL.md)
and `AGENTS.md` have the same Git blobs as the previous pin. This pass sampled
[#11874](https://github.com/vllm-project/vllm-omni/pull/11874) and
[#12083](https://github.com/vllm-project/vllm-omni/pull/12083), not all 191 commits.

- **Prove optional-dependency isolation at model resolution, not just at an
  import line.** In #12083, importing AURA's config previously executed the
  parent package initializer and loaded pipeline dependencies on a path that
  never selected AURA. The [merged regression](https://github.com/vllm-project/vllm-omni/blob/4fcab36c7a4e7d19628e0ec5b612c72dd57593c4/tests/diffusion/models/kyutai_aura/test_kyutai_aura_forward.py)
  uses a fresh interpreter to check that the resolver loads config but not the
  heavy modules, and separately checks that the lazy public exports still
  resolve. Do not globally hide shared packages such as `soxr`: that can break
  unrelated upstream imports before the assertion runs. The module-isolation
  test does not replace startup validation in the affected deployment.
- **Verify inclusion on the release tag, not by merge state or version text.**
  [v0.35.0rc1](https://github.com/vllm-project/vllm-omni/releases/tag/v0.35.0rc1)
  is a prerelease aligned with upstream vLLM 0.35.0. [Stable v0.34.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0)
  remains a separate target. The [exact comparison](https://github.com/vllm-project/vllm-omni/compare/4fcab36c7a4e7d19628e0ec5b612c72dd57593c4...3c25397fae0dad53c8c6fbadc8b569dfaf830af4)
  places rc1 36 commits behind the #12083 merge, so rc1 does not contain that
  merge. For a backport, compare patch content and confirm the equivalent commit
  is reachable from the cut tag. A candidate branch or GitHub Release alone
  does not prove the contents of a distributed wheel.

These are public source and release-history checks. No Dynamo startup, device
benchmark, package install, or upstream PR review was executed in this pass.

## Previous bounded audit, 2026-12-07 Asia/Shanghai

Frozen [upstream main](https://github.com/vllm-project/vllm-omni/commit/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4)
(`[Doc] Update vLLM-Omni WeChat QR code`, #11760).
The [compare from the previous pin](https://github.com/vllm-project/vllm-omni/compare/c3207dbe6eb0661ace748393c407a5692f9ffd7f...5652e9b0fc94d62315d604cf812d77dfa4c8a7a4)
reports 106 commits ahead and none behind (`ahead_by=106`, `behind_by=0`).
GitHub caps changed files at 300. This scheduled pass audited four merged
change paths in depth, not the full comparison. An earlier same-day snapshot
had frozen [`17e2de27fdd66ebf923622446fce1e12a8d245b1`](https://github.com/vllm-project/vllm-omni/commit/17e2de27fdd66ebf923622446fce1e12a8d245b1)
after 105 of those commits and recorded the two deployment and startup paths
below. The remaining commit, #11760, only replaces `docs/assets/WeChat.jpg`.
Continue to load the target revision's
[canonical review skill](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/.claude/skills/review-pr/SKILL.md).
That file is byte-identical to the 30 November pin (Git blob
`da9e0e0a2dd4eaeea346f62922158453500e922c`, exact-byte SHA-256
`e8528375c5e5ed7f7bc6ebdf6abccb9fedc229203ce9c29eaf5e8aaf218e5d6e`),
including `review-score.md`. On
[stable v0.34.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0)
the same path still lacks `review-score.md`.

Latest stable is still
[v0.34.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0),
resolving to `06a28821a7f72bdb436c3df656b10f67fded0846` (published 2026-11-22).
The [tag and this tip have diverged](https://github.com/vllm-project/vllm-omni/compare/06a28821a7f72bdb436c3df656b10f67fded0846...5652e9b0fc94d62315d604cf812d77dfa4c8a7a4)
(main 481 ahead, 81 behind); confirm behavior on the target branch.

- **Check the launch profile against the target tree.** After [#11326](https://github.com/vllm-project/vllm-omni/pull/11326),
  the [unsuffixed Qwen3-Omni duplex profile on main](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/vllm_omni/deploy/qwen3_omni_duplex.yaml)
  uses the native data plane and inherits the unsuffixed turn profile. On
  [stable v0.34.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0),
  the [same filename](https://github.com/vllm-project/vllm-omni/blob/06a28821a7f72bdb436c3df656b10f67fded0846/vllm_omni/deploy/qwen3_omni_duplex.yaml)
  still pins V1, and the [V2 profile has a suffix](https://github.com/vllm-project/vllm-omni/blob/06a28821a7f72bdb436c3df656b10f67fded0846/vllm_omni/deploy/qwen3_omni_duplex_mrv2.yaml).
  Resolve both the launch argument and any relative `base_config` before
  accepting an example or validation claim; do not backport filename changes
  from main by search and replace.
- **Distinguish startup from a serving assertion.** [#11660](https://github.com/vllm-project/vllm-omni/pull/11660)
  feeds the configured timeout through both headless CLI paths into the
  [deployment-ID poll](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/vllm_omni/engine/stage_engine_startup.py#L813-L841),
  with a 300-second fallback in the helper. The
  [mocked CPU test](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/tests/engine/test_headless_deployment_id_timeout.py)
  checks argument routing, poll budget and cleanup, not cold model startup.
  On the pre-fix [WebSocket shard](https://buildkite.com/vllm/vllm-omni/builds/21842#01a24b8c-0df8-4982-8072-fc66f99d6c98),
  the fixture supplied 600 seconds, but the headless stage timed out in setup
  before any realtime assertion. A green [PR Ready gate](https://buildkite.com/vllm/vllm-omni/builds/21847)
  did not select that H100 shard or the SHM leak job. For a recovery claim,
  require results from the affected cold-start jobs at the candidate revision;
  a stack failure before a job starts establishes neither pass nor regression.
- **Treat the 80/100 score as an author precheck gate, not a reviewer rubric change.**
  After [#11406](https://github.com/vllm-project/vllm-omni/pull/11406)
  (`3a8a9ea9047387977385ec8c3121b00776f156cd`, 2026-11-30),
  [AGENTS.md](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/AGENTS.md)
  (Git blob `f4248305bfddb892e323d38428b9e3ae9da7204a`, exact-byte SHA-256
  `c19fe5a335373a13286410d411707abaa63588f2a291f1e39ca8dfda94547b75`)
  points `precheck-pr` at author checks and AI-authored PR submission. The
  [PR template](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/.github/PULL_REQUEST_TEMPLATE.md#L45)
  (Git blob `bbd8febe24b084ed5dd0ae1b885b8a9ec6c145ea`) and
  [docs/contributing/README.md](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/docs/contributing/README.md#L253)
  (Git blob `5a3d2a37d0f7109fea4f7bf7169c46e9e998219b`) require running
  `precheck-pr`, and for coding-agent changes, including the independent
  pre-review score, reviewed base and head, and material validation gaps.
  [precheck-pr/SKILL.md](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/.claude/skills/precheck-pr/SKILL.md)
  (Git blob `5b53df394aaa1c2b49e6f684738c665e1a989e56`, exact-byte SHA-256
  `4622030bbf604e034246b498e08c4d88d5d824d176a0b2c35c89f4cb4ed430ee`)
  Step 5 ([L139-L164](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/.claude/skills/precheck-pr/SKILL.md#L139-L164))
  applies when a coding agent wrote or modified any submitted code, tests, or
  documentation, including mixed human and agent PRs. It requires a separate
  subagent that did not contribute to the change to run `review-pr` in local
  branch mode, loading the skill and rubric from the pinned target, or from a
  pinned upstream `main` revision if either is absent there, while keeping the
  Step 1 comparison range. Submission requires at least 80/100 and resolution
  of blocking findings; rescore if the target, head, or material evidence
  changes; if no subagent is available, keep submission pending. This does not
  change the canonical `review-pr` checklist, authorization, or delivery
  rules: an advisory score is still only produced when requested for a review,
  and it does not replace blockers or the verdict. On v0.34.0, `AGENTS.md`
  still describes `precheck-pr` as author self-checks, the template and
  precheck skill lack this step, and `review-score.md` is absent. When
  reviewing a main-targeted AI-authored PR, a missing score packet is a
  precheck or process gap against this gate; it is not itself a `review-pr`
  blocker, and this overlay still does not authorize posting or submitting
  upstream reviews.
- **Do not treat the tree as Apache-only.** After [#11521](https://github.com/vllm-project/vllm-omni/pull/11521)
  (`3ec0a6ff812bf600c752bb3c45149e373a2da1ea`, 2026-12-03),
  `vllm_omni/diffusion/models/sam3d_body/sam_licensed/` ships
  [LICENSE](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/vllm_omni/diffusion/models/sam3d_body/sam_licensed/LICENSE)
  (Git blob `015afa15981ce8e69d4aa5b707f4ad2e90513bec`, exact-byte SHA-256
  `45000ae4936d9555b4958ba37e657ef49f199bba36b0dda03a813533384aa579`;
  titled "SAM License", last updated November 19, 2025) and
  [NOTICE](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/vllm_omni/diffusion/models/sam3d_body/sam_licensed/NOTICE)
  (Git blob `420efa45e6cea37d3f63e6d3bad27eb56fef835c`, exact-byte SHA-256
  `049521eb9390d4966e30786ce071947d45996d99c10e8307596c1c707e477539`).
  The NOTICE states the Python files are adapted from
  `facebookresearch/sam-3d-body` revision
  `b5c765a0d89d789985e186d396315e7590887b94` and are under the SAM License,
  not Apache 2.0. The license grant is non-transferable; redistribution must
  be under the same agreement with a copy of it; use must comply with trade
  controls (LICENSE 1.a, 1.b.i, 1.b.v).
  [pyproject.toml](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/pyproject.toml)
  (Git blob `58d39e0da47953e82e3d3cf25bd0a00224d6a7f8`) still declares
  `license = "Apache-2.0"` at [L15](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/pyproject.toml#L15)
  and adds package data `LICENSE` and `NOTICE` for
  `vllm_omni.diffusion.models.sam3d_body.sam_licensed` at
  [L220](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/pyproject.toml#L220).
  The `check-spdx-header` hook in
  [.pre-commit-config.yaml](https://github.com/vllm-project/vllm-omni/blob/5652e9b0fc94d62315d604cf812d77dfa4c8a7a4/.pre-commit-config.yaml#L144)
  (Git blob `a9b5638d5a483a027af9391b872ffd5d8df8f796`) excludes
  `^vllm_omni/diffusion/models/sam3d_body/sam_licensed/`.
  This tree is absent from v0.34.0. When reviewing similar vendored or
  hook-excluded paths, read the bundled license and metadata rather than
  assuming the package license line covers every directory. This is a source
  audit of the merged tree, not a legal determination or a re-review of the
  model implementation.

This is a source and hosted-log audit, not an accelerator rerun or new
adjudicated benchmark. Selection, deduplication, corpus and routing are
unchanged. Open skills PRs [#6](https://github.com/hsliuustc0106/hsliuustc0106-skills/pull/6)
and [#17](https://github.com/hsliuustc0106/hsliuustc0106-skills/pull/17)
remain untouched; neither changes this overlay.

## Previous bounded audit, 2026-11-30 Asia/Shanghai

Frozen upstream main: [`c3207dbe6eb0661ace748393c407a5692f9ffd7f`](https://github.com/vllm-project/vllm-omni/commit/c3207dbe6eb0661ace748393c407a5692f9ffd7f)
(`[Doc] Use --deploy-config in the MiniCPM-o 4.5 turn recipe`, #11324).
The [delta from the 23 November pin](https://github.com/vllm-project/vllm-omni/compare/d43ccfac95effb191457895f74e93237ad7a66c6...c3207dbe6eb0661ace748393c407a5692f9ffd7f)
contains 193 commits (`ahead_by=193`, `behind_by=0`, commit list not
truncated). Every commit has a PR footer. The compare file list is capped at
300 and is therefore incomplete. Only the canonical review-skill scoring path
below was audited in depth. The other 192 merges were enumerated but not
reviewed.

Release inventory: 35 + empty page. Latest stable is still
[v0.34.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0),
resolving to `06a28821a7f72bdb436c3df656b10f67fded0846` (published 2026-11-22).
[v0.34.0rc1](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0rc1)
is a prerelease. The [tag and this tip have diverged](https://github.com/vllm-project/vllm-omni/compare/06a28821a7f72bdb436c3df656b10f67fded0846...c3207dbe6eb0661ace748393c407a5692f9ffd7f)
(main 375 ahead, 81 behind); confirm behavior on the target branch.

### New source-discovery pointer: evidence-based review scoring

[Merged #11141](https://github.com/vllm-project/vllm-omni/pull/11141)
(`0357ef322ea3b5d641744c1e32cda097c6ad68a2`, 2026-11-26) adds an advisory
numerical score that is used only when the user requests a score for the
reviewed revision. It does not replace blocker or verdict rules, and it uses
the same authorization and delivery rules as a normal review.

The canonical [SKILL.md](https://github.com/vllm-project/vllm-omni/blob/c3207dbe6eb0661ace748393c407a5692f9ffd7f/.claude/skills/review-pr/SKILL.md)
(Git blob `da9e0e0a2dd4eaeea346f62922158453500e922c`, exact-byte SHA-256
`e8528375c5e5ed7f7bc6ebdf6abccb9fedc229203ce9c29eaf5e8aaf218e5d6e`)
routes [review-score.md](https://github.com/vllm-project/vllm-omni/blob/c3207dbe6eb0661ace748393c407a5692f9ffd7f/.claude/skills/review-pr/references/checks/review-score.md)
when a numerical score is requested
([L105](https://github.com/vllm-project/vllm-omni/blob/c3207dbe6eb0661ace748393c407a5692f9ffd7f/.claude/skills/review-pr/SKILL.md#L105))
and places that score after the findings
([L238-L239](https://github.com/vllm-project/vllm-omni/blob/c3207dbe6eb0661ace748393c407a5692f9ffd7f/.claude/skills/review-pr/SKILL.md#L238-L239)).
The new check (Git blob `3120877703b11ffca27ca69111296df76530d096`,
exact-byte SHA-256
`ba22afebc960acf51e0da794155d80119c2b1cf6fa06017cade163d9d76d52a3`)
weights scope and intent 15, correctness and safety 25, validation 20, claim
evidence 30, and simplicity 10. Ratings are 0–3, or `N/A` when a dimension
is outside the change's scope. The total is
`100 * sum(weight * rating) / (3 * sum(applicable weights))`, rounded to the
nearest integer with halves up. Withhold the total if the snapshot is stale or
a material portion of the diff could not be reviewed.

Hard rules, applied first: claim evidence is 0/3 if any required output or
benchmark artifact from the new
[modality matrix](https://github.com/vllm-project/vllm-omni/blob/c3207dbe6eb0661ace748393c407a5692f9ffd7f/.claude/skills/review-pr/references/checks/perf-verification.md#L54-L77)
is missing or inaccessible, even when hashes or metric summaries exist;
simplicity is 0/3 if the diff adds or rewrites an explanatory code comment
(license headers, shebangs, tool directives, and required docstrings are
exempt).
[perf-verification.md](https://github.com/vllm-project/vllm-omni/blob/c3207dbe6eb0661ace748393c407a5692f9ffd7f/.claude/skills/review-pr/references/checks/perf-verification.md)
(Git blob `e90b477f6569f57f6ee86f6a939eb36af32a1121`, exact-byte SHA-256
`7c3faec630c06635a14abed8c780a9cc7f8197c8640f8dadeb38b94d7f5b65f3`)
adds that matrix and binds artifacts to revisions, checkpoint, input, seed,
and runtime configuration.
[general-checks.md](https://github.com/vllm-project/vllm-omni/blob/c3207dbe6eb0661ace748393c407a5692f9ffd7f/.claude/skills/review-pr/references/process/general-checks.md)
(Git blob `6634054e1bfa7864391e89bc68a915c073ab6f86`, exact-byte SHA-256
`a8f34cb2b3568456f6ca287c8ecb924c7438ad962019bf16cc4d1ddeb1334ebe`)
requires removing explanatory comments added or rewritten by the diff
([L26-L29](https://github.com/vllm-project/vllm-omni/blob/c3207dbe6eb0661ace748393c407a5692f9ffd7f/.claude/skills/review-pr/references/process/general-checks.md#L26-L29))
and points scored reviews at the simplicity rule. The other review-pr
references, including routing and execution, are byte-identical to the
23 November pin.

This is current-main guidance. On [v0.34.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0)
the canonical SKILL.md is still blob
`96e9116e1c902e7197130d44fdfe9584ca1d4c34` (identical to the prior pin),
`review-score.md` is absent, and the tagged perf-verification and
general-checks blobs match the 23 November pin. Do not apply the scoring
contract or the new artifact matrix when reviewing against the release tag.

Also re-read at this tip, but not audited in depth:
[AGENTS.md](https://github.com/vllm-project/vllm-omni/blob/c3207dbe6eb0661ace748393c407a5692f9ffd7f/AGENTS.md)
via [#10928](https://github.com/vllm-project/vllm-omni/pull/10928) now points
authors to the [design index](https://github.com/vllm-project/vllm-omni/blob/c3207dbe6eb0661ace748393c407a5692f9ffd7f/docs/design/index.md)
before changing a documented subsystem (Git blob
`0d8236351cb8b570feb7c6080fd94b7922f47c10`, exact-byte SHA-256
`b49315e5deb2f08c881aee2bf89bd20be711906129247c5ab8318fff13994b40`);
the tagged AGENTS.md remains blob `2cdf07dd33e098d8784d1607647e3d7cd3bf96c4`.
[#11161](https://github.com/vllm-project/vllm-omni/pull/11161) adds
`.claude/skills/inference-perf-optimization/`, a separate performance
optimization skill rather than a second review checklist, and is also absent
from v0.34.0.

### Validation and limits

Personal main baseline: `ec87c9c4719df2f3e7daa29caa5deccd1e4db369`.
All 13 open skill PRs were enumerated (13 + empty page). PR6 remains at
`68d7b38df04c382e9e51c9fde28428181d3bc5a8`; PR17 remains at
`f01a5df38f337e65d80f420e6b22e0b30a5237af`. Their recorded 4- and 18-file
scopes and heads are unchanged. Neither branch nor its human edits was changed.
After 23 November this supplement lives under
`skills/repository-maintenance/references/projects/vllm-omni/` following
merged [#30](https://github.com/hsliuustc0106/hsliuustc0106-skills/pull/30);
this pass does not restore the retired `skills/vllm-omni-review/` entrypoint.
Only this supplement changes; canonical checklist, selection policy, quotas,
review authority and routing installation remain unchanged. The offline suite
passes 282 tests, including 37 Omni selection, corpus grounding/severity/routing
and packaging checks. The two historical defect
families/four bounded outcomes remain unchanged; no new calibration sample,
reviewer accuracy or upstream test pass is claimed. No GPU, model inference,
distributed runtime or live selection collector ran.

## Previous bounded audit, 2026-11-23 Asia/Shanghai

Frozen upstream main: [`d43ccfac95effb191457895f74e93237ad7a66c6`](https://github.com/vllm-project/vllm-omni/commit/d43ccfac95effb191457895f74e93237ad7a66c6)
(`[Doc] Update vLLM-Omni WeChat QR code`, #10974).
The [delta from the earlier same-day pin](https://github.com/vllm-project/vllm-omni/compare/bed8b53c013e46896e1862f8e6825eccbe6dfd23...d43ccfac95effb191457895f74e93237ad7a66c6)
contains 11 commits and 63 files on a single comparison page (`ahead_by=11`,
`behind_by=0`, not truncated). Only the startup replica-exit path below was
audited in depth. The other ten merges — #9408, #10962, #10961, #10940, #10963,
#10966, #10965, #10968, #10969, and #10974 — were enumerated but not reviewed.

Release inventory: 35 + empty page. Latest stable is
[v0.34.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0),
resolving to `06a28821a7f72bdb436c3df656b10f67fded0846` (published 2026-11-22).
[v0.34.0rc1](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0rc1)
is a prerelease. The tag and main remain diverged; confirm behavior on the
target branch. Re-read the canonical review skill and its routing reference at
this tip; they are byte-identical to the earlier same-day pin, as are the
Nemotron worker transport test and MiniCPM-o duplex E2E assertion cited there.

### New source-discovery pointer: startup replica-exit isolation

[Merged #10881](https://github.com/vllm-project/vllm-omni/pull/10881) lets a
single-API-server startup continue when a colocated EngineCore exits before
READY, as long as every required stage still has a replica that can become
ready. Failed slots stay empty so routing keeps the original replica IDs.
If a required stage loses every replica, startup still fails and initialized
clients are cleaned up.

The handshake converts a readiness `RuntimeError` to
`LocalReplicaStartupError` only when `num_api_servers == 1` and a process
sentinel already confirms the local EngineCore exited
([`launch_stage_replica`](https://github.com/vllm-project/vllm-omni/blob/d43ccfac95effb191457895f74e93237ad7a66c6/vllm_omni/engine/stage_engine_startup.py#L1134-L1265)).
Timeouts without an exit, and the multi-API-server path, still propagate the
original error. [`StageRuntime`](https://github.com/vllm-project/vllm-omni/blob/d43ccfac95effb191457895f74e93237ad7a66c6/vllm_omni/engine/stage_runtime.py#L1094-L1136)
logs that isolated exit and continues while `replicas_left` for the stage is
positive; the last replica, or any other exception, fails the group. Assembly
keeps the sparse client list and errors if a stage's slots are all `None`
([`_assemble_stage_pools`](https://github.com/vllm-project/vllm-omni/blob/d43ccfac95effb191457895f74e93237ad7a66c6/vllm_omni/engine/stage_runtime.py#L1495-L1518)).
[`StagePool`](https://github.com/vllm-project/vllm-omni/blob/d43ccfac95effb191457895f74e93237ad7a66c6/vllm_omni/engine/stage_pool.py#L270-L284)
reserves those empty indexes so later routing and metrics do not compact IDs.

Because a replica that died during handshake never emits a runtime death
notification, [`DuplexOrchestrator`](https://github.com/vllm-project/vllm-omni/blob/d43ccfac95effb191457895f74e93237ad7a66c6/vllm_omni/engine/duplex_orchestrator.py#L126-L130)
marks each empty slot unavailable when placement is built.
[`live_group_count`](https://github.com/vllm-project/vllm-omni/blob/d43ccfac95effb191457895f74e93237ad7a66c6/vllm_omni/engine/duplex/replica_placement.py#L152-L184)
counts complete groups still owned by this frontend, including groups that are
only at capacity. Opening a session when that count is zero returns
`replica_unavailable`, with `retryable` set only when `frontend_count > 1`.
If a complete group is still live but capacity is exhausted, the error remains
retryable `resource_exhausted`. The session manager
[checks availability before a global-capacity rejection](https://github.com/vllm-project/vllm-omni/blob/d43ccfac95effb191457895f74e93237ad7a66c6/vllm_omni/engine/duplex/session/manager.py#L628-L634),
so a vanished topology wins over a temporary full slot. The
[stage-config note](https://github.com/vllm-project/vllm-omni/blob/d43ccfac95effb191457895f74e93237ad7a66c6/docs/configuration/stage_configs.md#L166-L170)
says a frontend that starts with no complete group skips duplex warmup and
logs a warning; ordinary chat can still be served. With multiple frontends,
the client can reconnect to try another frontend.

This extends the 9 November caller-selected `replica_id` and 16 November
session-affinity guidance: do not collapse empty startup slots, and do not
treat `resource_exhausted` and `replica_unavailable` as the same admission
failure.

The focused CPU tests cover sibling preservation
([`test_startup_crash_preserves_sibling_and_replica_id`](https://github.com/vllm-project/vllm-omni/blob/d43ccfac95effb191457895f74e93237ad7a66c6/tests/engine/test_async_omni_engine_stage_init.py#L1600-L1652)),
implicit versus explicit crossed failures
([`test_crossed_startup_failures_respect_session_groups`](https://github.com/vllm-project/vllm-omni/blob/d43ccfac95effb191457895f74e93237ad7a66c6/tests/engine/test_duplex_orchestrator.py#L1415-L1438)),
per-frontend `live_group_count`
([`test_live_group_count_tracks_only_this_frontends_replicas`](https://github.com/vllm-project/vllm-omni/blob/d43ccfac95effb191457895f74e93237ad7a66c6/tests/engine/duplex/test_replica_placement.py#L147-L171)),
and unavailable-group precedence while a last session is closing
([`test_no_live_group_takes_precedence_while_last_session_is_closing`](https://github.com/vllm-project/vllm-omni/blob/d43ccfac95effb191457895f74e93237ad7a66c6/tests/engine/duplex/test_session_manager.py#L2043-L2061)).
They stub EngineCore and load no model weights. This audit ran no upstream
tests, GPU jobs, or the author's MiniCPM-o 4.5 startup-fault runs. Implicit
grouping may still form a crossed surviving pair; an explicit aligned-pair
topology fails closed and keeps the configured groups. `route()` can also
raise `replica_unavailable` if a reserved group later becomes unavailable;
this audit does not treat that mid-session path as additional admission
evidence.

This is current-main guidance. The v0.34.0 tag's
`stage_engine_startup.py` does not define `LocalReplicaStartupError`,
`protocol/duplex/errors.py` does not mention `replica_unavailable`, and
`test_startup_crash_preserves_sibling_and_replica_id` is absent from the
tagged `test_async_omni_engine_stage_init.py`. No release or
release-candidate runtime pass is asserted. The later #10969 commit also
edits `vllm_omni/metrics/definitions.py`; on this tip the admission-reject
reason set still includes `replica_unavailable`.

### Validation and limits

Personal main baseline: `81c0bd72ca2db9da28788ae423f359bfce545328`.
All 13 open skill PRs were enumerated (13 + empty page). PR6 remains at
`68d7b38df04c382e9e51c9fde28428181d3bc5a8`; PR17 remains at
`f01a5df38f337e65d80f420e6b22e0b30a5237af`. Their recorded 4- and 18-file
scopes and heads are unchanged. Neither branch nor its human edits was changed.
Only this supplement changes; canonical checklist, selection policy, quotas,
review authority and routing installation remain unchanged. The offline suite
passes 268 tests, including 37 Omni selection, corpus grounding/severity/routing
and packaging checks. The two historical defect families/four bounded outcomes
remain unchanged; no new calibration sample, reviewer accuracy or upstream test
pass is claimed. No GPU, model inference, distributed runtime or live selection
collector ran.

## Previous bounded audit, 2026-11-23 Asia/Shanghai (earlier pin)

Frozen upstream main: [`bed8b53c013e46896e1862f8e6825eccbe6dfd23`](https://github.com/vllm-project/vllm-omni/commit/bed8b53c013e46896e1862f8e6825eccbe6dfd23).
The [comparison from the last audited pin](https://github.com/vllm-project/vllm-omni/compare/7873c0b35c54cb7211bc16075b7cdff503026d76...bed8b53c013e46896e1862f8e6825eccbe6dfd23)
reports 258 new commits; the file list is capped at 300. This pass inspected
two transport/measurement paths, not the entire delta. The canonical skill
and its routing reference retain their prior blobs. Latest stable is
[v0.34.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0), resolving to `06a28821a7f72bdb436c3df656b10f67fded0846`.
The [tag and frozen main have diverged](https://github.com/vllm-project/vllm-omni/compare/06a28821a7f72bdb436c3df656b10f67fded0846...bed8b53c013e46896e1862f8e6825eccbe6dfd23)
(main 171 ahead, 81 behind); confirm behavior on the target branch.

### MRv2 audio transport: verify the receiver and EOF

[Merged #10721](https://github.com/vllm-project/vllm-omni/pull/10721) is already represented in v0.34.0:
the runtime and focused worker test files have identical blobs on the tag
and frozen main. Review follow-ups through the OmniConnector and affected
model contracts, not just a sender-side processor. The
[pinned Nemotron worker test](https://github.com/vllm-project/vllm-omni/blob/06a28821a7f72bdb436c3df656b10f67fded0846/tests/worker_v2/test_omni_data_plane.py#L1060-L1117)
uses the real processor, shared-memory connector, receiver and Talker timeline
reader. It covers both draining and buffering, including EOF with no new model
output: a cumulative token prefix is replaced, not appended a second time.
Its shim replaces the sender write loop and it loads no model weights;
this is not an end-to-end serving, inter-node or GPU acceptance result.

### MiniCPM-o duplex latency: verify where the clock starts

The [tagged E2E assertion](https://github.com/vllm-project/vllm-omni/blob/06a28821a7f72bdb436c3df656b10f67fded0846/tests/e2e/online_serving/test_minicpmo_4_5_duplex.py#L47-L62)
checks nonnegative latency, which alone would also accept the client-clock
fallback. [Merged #7872](https://github.com/vllm-project/vllm-omni/pull/7872) strengthens the
[main E2E assertion](https://github.com/vllm-project/vllm-omni/blob/bed8b53c013e46896e1862f8e6825eccbe6dfd23/tests/e2e/online_serving/test_minicpmo_4_5_duplex.py#L47-L65)
to require the server-request-start source and accepted native-append origin
for both TTFT and TTFP. This is a main-only test-strength change relative
to the inspected tag, not evidence that the tag lacks server timing. For
latency follow-ups, verify the actual server event producer and the client
fallback separately, and require a run that selects the assertions.

### Validation and limits

Personal main baseline: `2785f48cbd67210148a0b07af28e6f7514ff24f0`.
The 13 open personal-repo PRs were listed; PR6 and PR17 have the same heads
and 4-/18-file scopes as the earlier audit. Neither edits this supplement.
This change leaves the canonical checklist, installed routing, portable
selector, quotas, and historical calibration set unchanged (two defect
families, four paired outcomes). No reviewer-accuracy claim, upstream test
execution, or live GPU verification is made. The local offline suite ran
268 tests.

## Bounded audit, 2026-11-16 Asia/Shanghai

Frozen upstream main: [`7873c0b35c54cb7211bc16075b7cdff503026d76`](https://github.com/vllm-project/vllm-omni/commit/7873c0b35c54cb7211bc16075b7cdff503026d76)
(`[Bugfix] Reset MiniCPM-o NPU host sampler at duplex segment boundaries`, #10319).
The [delta from the earlier same-day pin](https://github.com/vllm-project/vllm-omni/compare/0f55c39eb07ccc349d57ae436f99f7a612a2dd16...7873c0b35c54cb7211bc16075b7cdff503026d76)
contains 9 commits and 45 files on a single comparison page (`ahead_by=9`,
`behind_by=0`, not truncated). Only the StagePool session-affinity path below was
audited in depth. The other eight merges — #10411, #10413, #10414, #8248,
#10377, #10248, #10416, and #10319 — were enumerated but not reviewed.

Release inventory: 33 + empty page. Latest stable remains
[v0.32.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.32.0)
(2026-10-28); [v0.33.0rc1](https://github.com/vllm-project/vllm-omni/releases/tag/v0.33.0rc1)
(2026-11-04) is a prerelease. Re-read pinned AGENTS, CONTRIBUTING, lessons, the
canonical review skill, and review-routing at this tip; their blob identities
are unchanged from the 9 November audit (`AGENTS.md`
`2cdf07dd33e098d8784d1607647e3d7cd3bf96c4`, `CONTRIBUTING.md`
`eb860dd1e8ea78ed59d0c7f983e1f9f220cbf8da`, lessons
`cadf97b2c35fe0fa80ea41afc7f825b7f7d5a841`, canonical skill
`96e9116e1c902e7197130d44fdfe9584ca1d4c34`, routing
`292ab4d8021c53beaafd68d55b842e9aaa6faef1`). The Mooncake joint-cache paths
recorded in the earlier same-day audit remain byte-identical at this tip
(connector `848bb3b00e0497dbcd4e62001e7d8e416959aeee`, design
`cc3b2dde6e951f7984dc28116ab1d3056e5febb2`, config fixtures
`a80c44339d70533f2f4ff2980c69bd642d5bace3`).

### New source-discovery pointer: session-to-replica placement

[Merged #9821](https://github.com/vllm-project/vllm-omni/pull/9821) adds a bounded
session → replica ledger on `StagePool` so a diffusion follow-up is routed to the
replica that already holds that session's KV, instead of being round-robined by
request id.

Identity is read from sampling-params `extra_args`: a typed
`ARDiffusionTickRequest` wins over legacy `session_id` / `reset` / `chunk_base`
fields when both are present
([`session_id_of` / reset / chunk base](https://github.com/vllm-project/vllm-omni/blob/7873c0b35c54cb7211bc16075b7cdff503026d76/vllm_omni/engine/stage_pool.py#L92-L156)).
The diffusion `submit_initial` path is the producer that binds from those
params. A [caller pin and a session binding are reconciled as one ledger](https://github.com/vllm-project/vllm-omni/blob/7873c0b35c54cb7211bc16075b7cdff503026d76/vllm_omni/engine/stage_pool.py#L616-L630):
a pin that contradicts the live holder is refused, a matching pin is kept, and a
pin on a holderless session adopts it. After submit, [whatever replica the
request ran on becomes the holder](https://github.com/vllm-project/vllm-omni/blob/7873c0b35c54cb7211bc16075b7cdff503026d76/vllm_omni/engine/stage_pool.py#L1563-L1601),
an explicit pin included. An explicit reset is executed on the current holder so
that worker can release KV and grants; after holder loss, reset may start cold.

[Lost-holder lookup](https://github.com/vllm-project/vllm-omni/blob/7873c0b35c54cb7211bc16075b7cdff503026d76/vllm_omni/engine/stage_pool.py#L991-L1067)
defaults to recording the loss and returning `None` (a cold restart). Pass
`allow_cold=False` to raise `StageUnavailableError` instead of silently dropping
history. Stale is cleared only on `release_session`. Evicting a live binding
costs stickiness only: the next request is served cold, not failed. Aged-out
owner records keep retired session ids, and submit also fail-closes when a
non-reset request continues from a non-zero chunk base with no live holder,
independent of how many loss records the pool still remembers.

This extends the 9 November caller-selected `replica_id` guidance: do not keep a
pin ledger and a session ledger that disagree, and do not report a follow-up
served by a replica that never held the session as a continuation.

The [27 CPU `core_model` fixtures](https://github.com/vllm-project/vllm-omni/blob/7873c0b35c54cb7211bc16075b7cdff503026d76/tests/engine/test_stage_pool_session_affinity.py)
cover follow-up routing, pin/holder reconciliation, stale and retired refusal,
reset, and distributed abort/interaction routes. They are not proof of real
multi-replica GPU or membership-race behavior; this audit ran no upstream tests
or model jobs. No design-page change landed in #9821 itself (18 files in the
merge commit).
[`docs/features/independent_stage_execution.md`](https://github.com/vllm-project/vllm-omni/blob/7873c0b35c54cb7211bc16075b7cdff503026d76/docs/features/independent_stage_execution.md)
is unchanged (blob `bb0265c8e67fa8b6ea71a9aae74b811276677712`) and still documents
only caller-selected `replica_id`.
[`docs/design/feature/realtime_ar_diffusion.md`](https://github.com/vllm-project/vllm-omni/blob/7873c0b35c54cb7211bc16075b7cdff503026d76/docs/design/feature/realtime_ar_diffusion.md#L175-L186)
still states that an AR-Diffusion stage must have exactly one replica; do not
treat that sentence as proof that the new StagePool ledger is absent.

Anchors: StagePool blob `1acedea7c9d3401f2bb027470f59ab632e03b7ab`;
session-affinity tests blob `1cb53f8f82186e628d4065993de52a8ecf5a88c6`;
request-binding helper blob `39f36c26615d7f41b1ca998380d929954ba658ac`.
This is current-main guidance. `v0.32.0` and `v0.33.0rc1` have `stage_pool.py`
but neither defines `session_id_of` / `MAX_SESSION_BINDINGS`, and both lack
`tests/engine/test_stage_pool_session_affinity.py` and
`vllm_omni/experimental/ar_diffusion/request_binding.py` (HTTP 404 on those
paths). No release or release-candidate runtime pass is asserted.

### Validation and limits

Personal main baseline: `89b0abfa0455da536ec286e8c2258929715f79ee`.
All 13 open skill PRs were enumerated (13 + empty page). PR6 remains at
`68d7b38df04c382e9e51c9fde28428181d3bc5a8`; PR17 remains at
`f01a5df38f337e65d80f420e6b22e0b30a5237af`. Their recorded 4- and 18-file
scopes and heads are unchanged. Neither branch nor its human edits was changed.
Only this supplement changes; canonical checklist, selection policy, quotas,
review authority and routing installation remain unchanged. The offline suite
passes 267 tests, including 37 Omni selection, corpus grounding/severity/routing
and packaging checks. The two historical defect families/four bounded outcomes
remain unchanged; no new calibration sample, reviewer accuracy or upstream test
pass is claimed. No GPU, model inference, distributed runtime or live selection
collector ran.

## Previous bounded audit, 2026-11-16 Asia/Shanghai (earlier pin)

The [comparison from the November 9 pin](https://github.com/vllm-project/vllm-omni/compare/62876f40ac77f14dccc4ab9d332e9d5110875ab9...0f55c39eb07ccc349d57ae436f99f7a612a2dd16)
reports 195 new commits at the inspected main revision; the comparison file list
is capped at 300. Only the source path below was audited in depth. The canonical
review skill and process routing are unchanged. The latest stable release is
[v0.32.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.32.0);
[v0.33.0rc1](https://github.com/vllm-project/vllm-omni/releases/tag/v0.33.0rc1)
is a prerelease. The design and connector paths below are absent on the stable
tag. Do not infer release-candidate support from this main-only audit.

### Follow-up reviews: Mooncake joint KV and hidden-state cache

[Merged #10107](https://github.com/vllm-project/vllm-omni/pull/10107) adds an
experimental external-only cache for unquantized Qwen3-Omni Thinker turn serving
on CUDA / Model Runner V2 with single-rank parallelism. The
[admission checks](https://github.com/vllm-project/vllm-omni/blob/0f55c39eb07ccc349d57ae436f99f7a612a2dd16/vllm_omni/distributed/kv_transfer/mooncake/connector.py#L295-L329)
reject local prefix caching, speculation, LoRA and duplex. Two-level cache
cooperation is deferred. The
[lookup and load contract](https://github.com/vllm-project/vllm-omni/blob/0f55c39eb07ccc349d57ae436f99f7a612a2dd16/docs/design/feature/mooncake_kv_hs_cache.md#L69-L100)
requires matching KV and hidden-state objects plus a completion record for each
reused block. Trace both receive paths and
[attempt fencing, cancellation and reset](https://github.com/vllm-project/vllm-omni/blob/0f55c39eb07ccc349d57ae436f99f7a612a2dd16/docs/design/feature/mooncake_kv_hs_cache.md#L129-L150)
when evaluating changes. A late restore must not reach a newer attempt, and an
online reset is not a supported way to invalidate old weights.

The [configuration fixtures](https://github.com/vllm-project/vllm-omni/blob/0f55c39eb07ccc349d57ae436f99f7a612a2dd16/tests/engine/test_map_offload_config.py#L260-L285)
check external-only admission, not real Store or GPU behavior. For a deployment
claim, look for the [opt-in Store and GPU acceptance tests](https://github.com/vllm-project/vllm-omni/blob/0f55c39eb07ccc349d57ae436f99f7a612a2dd16/docs/design/feature/mooncake_kv_hs_cache.md#L247-L265),
which are not run in CI. This is source inspection only; no upstream tests or
model runs were executed. No new adjudicated calibration cases, policy changes,
or reviewer-accuracy claims.

## Previous bounded audit, 2026-11-09 Asia/Shanghai

- Frozen upstream main: [`62876f40ac77f14dccc4ab9d332e9d5110875ab9`](https://github.com/vllm-project/vllm-omni/commit/62876f40ac77f14dccc4ab9d332e9d5110875ab9).
  The [delta from the previous audited pin](https://github.com/vllm-project/vllm-omni/compare/effab8c866b1196406ef5b25e064714a82a74d42...62876f40ac77f14dccc4ab9d332e9d5110875ab9)
  contains 126 commits (100 + 26 + empty page); the comparison file list is
  capped at 300. This remains a bounded source-discovery audit, not a review of
  every changed file or an upstream approval.
- Release inventory: 33 + empty page. Latest stable remains
  [v0.32.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.32.0)
  (2026-10-28); [v0.33.0rc1](https://github.com/vllm-project/vllm-omni/releases/tag/v0.33.0rc1)
  (2026-11-04) is explicitly a prerelease. Do not call the release candidate
  stable or extrapolate this main audit into its runtime behavior.
- Re-read pinned AGENTS, CONTRIBUTING, lessons and the canonical review skill.
  Their blob identities are unchanged from the preceding audit. The canonical
  skill remains `96e9116e1c902e7197130d44fdfe9584ca1d4c34`; the live
  [routing reference](https://github.com/vllm-project/vllm-omni/blob/62876f40ac77f14dccc4ab9d332e9d5110875ab9/.claude/skills/review-pr/references/process/review-routing.md)
  is now blob `292ab4d8021c53beaafd68d55b842e9aaa6faef1` and routes multi-stage
  performance claims to `omni-perf-opt`. Load references at the resolved target
  commit even when the entrypoint skill itself has not changed.

### New source-discovery pointer: caller-selected stage replicas

[Merged #9729](https://github.com/vllm-project/vllm-omni/pull/9729) extends the
experimental, opt-in, trusted-caller `/v1/run` path with a stage-local
`replica_id`. The [current contract](https://github.com/vllm-project/vllm-omni/blob/62876f40ac77f14dccc4ab9d332e9d5110875ab9/docs/features/independent_stage_execution.md)
requires an attached/live selected replica, rejects unavailable selections without
fallback, and keeps automatic balancing when the field is omitted. Identical IDs
in different stages need not identify the same worker. The existing environment
gate, no-async-chunk limitation and raw-payload caller responsibilities remain.

Trace both [entry and downstream forwarding](https://github.com/vllm-project/vllm-omni/blob/62876f40ac77f14dccc4ab9d332e9d5110875ab9/vllm_omni/entrypoints/openai/serving_run.py)
and [StagePool admission](https://github.com/vllm-project/vllm-omni/blob/62876f40ac77f14dccc4ab9d332e9d5110875ab9/vllm_omni/engine/stage_pool.py#L574-L666).
Pre-admission requested intent is distinct from an active affinity. Frontend
multimodal preflight cannot replace admission revalidation after membership
changes; cleanup must release requested intent as well as bindings. Do not
silently substitute a different worker when an explicit selection becomes stale.
The [API fixtures](https://github.com/vllm-project/vllm-omni/blob/62876f40ac77f14dccc4ab9d332e9d5110875ab9/tests/entrypoints/openai_api/test_serving_run.py)
cover forwarding, strict/nonnegative IDs, and request-local rejection. Source
inspection is not proof of real distributed membership-race or CUDA behavior.

Anchors: documentation blob `bb0265c8e67fa8b6ea71a9aae74b811276677712`;
serving blob `f15c2db8fb2bdcafc0aa1a2021d16026f8001610`; StagePool blob
`4f90bec1666452597bb0d77d5ddd73f868bdd731`; API-test blob
`9eee79a2385fc5cb73d2eb9178dc534fc7eff411`. This is current-main guidance;
`v0.32.0` has no `vllm_omni/entrypoints/openai/protocol/run.py` at the inspected
path. No release-candidate compatibility or runtime pass is asserted.

### Validation and limits

Personal main baseline: `5e12388422ce5a5ae5f60400bb48472d25ee699f`.
All 13 open skill PRs were enumerated (13 + empty page); PR6 and PR17 retain
previously recorded heads and their complete 4-/18-file scopes were inspected.
Neither branch nor its human edits was changed. Only this supplement changes;
canonical checklist, selection policy, quotas, review authority and routing
installation remain unchanged. The offline suite passes 266 tests, including
existing selection, corpus grounding/severity/routing and packaging checks.
The two historical defect families/four bounded outcomes remain unchanged; no
new calibration sample, reviewer accuracy or upstream test pass is claimed.
No GPU, model inference, distributed runtime or live selection collector ran.

## Previous bounded audit, 2026-11-02 Asia/Shanghai

- Frozen upstream main:
  [`effab8c866b1196406ef5b25e064714a82a74d42`](https://github.com/vllm-project/vllm-omni/commit/effab8c866b1196406ef5b25e064714a82a74d42).
  The [prior-pin
  comparison](https://github.com/vllm-project/vllm-omni/compare/9a095b910a66a9243c00af17607c55ce4fdcb938...effab8c866b1196406ef5b25e064714a82a74d42)
  contains 2 commits and 45 files on a single comparison page (ahead_by=2,
  behind_by=0). This is a bounded contract/source audit, **not** an exhaustive
  changed-file or PR review.
- Release inventory was fully paginated (32 + 0). Latest stable remains
  [v0.32.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.32.0), published
  2026-10-28 10:10:49 UTC, annotated tag
  `151b80ecfb0184d408ab206e0bafd73aad7a5e51` → commit
  `5917730a4b02aedb44d374173cdc1b10484ccd52`. The release-to-main comparison remains
  **diverged**, now 279 commits ahead / 16 behind. The weight-sharing package below
  is **main-only**: the stable tag tree has no `vllm_omni/distributed/weight_sharing/`
  directory (HTTP 404 on that path at `v0.32.0`).
- Re-read pinned `AGENTS.md`, `CONTRIBUTING.md`, `docs/contributing/ci/lessons.md`,
  and canonical `.claude/skills/review-pr/SKILL.md` at this tip. Blobs are unchanged
  from the earlier same-day pin (`AGENTS.md` `2cdf07dd33e098d8784d1607647e3d7cd3bf96c4`,
  `CONTRIBUTING.md` `eb860dd1e8ea78ed59d0c7f983e1f9f220cbf8da`, lessons
  `cadf97b2c35fe0fa80ea41afc7f825b7f7d5a841`). Canonical skill remains blob
  `96e9116e1c902e7197130d44fdfe9584ca1d4c34`, SHA-256
  `23ff085a2e6e00bcae644217adb43c94432d773e78d13e124f33b3283af77a53`; no canonical
  checklist replacement is needed. Existing weight-transfer / host-weight design and
  user-guide docs are also unchanged across this delta. [#9392](https://github.com/vllm-project/vllm-omni/pull/9392)
  is CI/CPU-coverage and xdist port hygiene only and is out of scope for rediscovery,
  except that it churned `tests/distributed/omni_connectors/test_nixl_connector.py`
  (blob `cde697acee35ab3ae2cacfbee8e8a073253543bf` → `de271149f3617d9a22532fee19229eec7579d7aa`) without changing
  the NIXL connector contract source.

### New source-discovery pointers

1. **Persistent CUDA IPC weight-sharing backend is foundation-only; callers own
   control-plane routing, pairing, and uncertain-failure reporting.**
   [#9333](https://github.com/vllm-project/vllm-omni/pull/9333) adds
   [`vllm_omni/distributed/weight_sharing/`](https://github.com/vllm-project/vllm-omni/tree/effab8c866b1196406ef5b25e064714a82a74d42/vllm_omni/distributed/weight_sharing)
   for colocated rank-paired sharing of finalized backbone storages. The
   [package boundary](https://github.com/vllm-project/vllm-omni/blob/effab8c866b1196406ef5b25e064714a82a74d42/vllm_omni/distributed/weight_sharing/__init__.py#L1-L10)
   creates no sockets/threads, does not replace the request KV connector, and leaves
   model binding/process supervision to callers; worker/serving integration is
   explicitly deferred. The
   [backend contract](https://github.com/vllm-project/vllm-omni/blob/effab8c866b1196406ef5b25e064714a82a74d42/vllm_omni/distributed/weight_sharing/backend.py#L3-L9)
   requires the trusted caller to route opaque metadata, call `mark_failed` on
   uncertain delivery/peer outcomes, never replay a bundle into a replacement
   consumer, and not treat a lost RPC response as proof that CUDA resources were
   released. Owner-thread mutations and poison-on-uncertain-failure retain resources
   for teardown rather than guessing safe cleanup
   ([`mark_failed`](https://github.com/vllm-project/vllm-omni/blob/effab8c866b1196406ef5b25e064714a82a74d42/vllm_omni/distributed/weight_sharing/backend.py#L215-L227)).
   [CPU contracts](https://github.com/vllm-project/vllm-omni/blob/effab8c866b1196406ef5b25e064714a82a74d42/vllm_omni/distributed/weight_sharing/contracts.py#L3-L7)
   identify PyTorch storages (not CUDA allocations), reduce each storage once per
   session, and keep descriptors free of tensor data/callables. The
   [Torch CUDA IPC codec](https://github.com/vllm-project/vllm-omni/blob/effab8c866b1196406ef5b25e064714a82a74d42/vllm_omni/distributed/weight_sharing/torch_cuda_ipc_codec.py#L171-L182)
   requires Linux + NVIDIA CUDA, the native PyTorch caching allocator, and rejects
   non-matching device UUIDs / unsupported ABIs; it targets the PyTorch ≥ 2.13.0
   reducer interfaces. When reviewing follow-up integration PRs, check identity/TP
   pairing, bundle non-replay, poison vs closed disposition, and external tensor
   reference removal on `close_import` — do not treat unit coverage as serving
   readiness. [CPU backend/contract
   fixtures](https://github.com/vllm-project/vllm-omni/blob/effab8c866b1196406ef5b25e064714a82a74d42/tests/distributed/weight_sharing/test_backend.py)
   and [CUDA failure
   lifetimes](https://github.com/vllm-project/vllm-omni/blob/effab8c866b1196406ef5b25e064714a82a74d42/tests/distributed/weight_sharing/test_cuda_ipc_failures.py)
   cover poison/`mark_failed`, owner-thread checks, and withheld cleanup; they are
   not multi-node serving or model-integration evidence.

Source identity anchors: `weight_sharing/__init__.py` blob
`7fb2b5ac3716550e4d36eae33299c8dec85e5aa7`; `backend.py` blob
`7864b34d50bb8a5260fd51e2c8d693da5be80f1b`; `contracts.py` blob
`42b0c34700a8dc5d1a4f3a8342cbe5615263fc8c`; `torch_cuda_ipc_codec.py` blob
`5dd82b7f294e5cb76a120943d42a0448556ebd95`. Selected tests:
`test_weight_sharing_contracts.py` blob `8a5ba834b76ddaf42c18bbe39d7638c934b2c9f6`,
`test_backend.py` blob `75909dbf9d9804590147b55041e1a1b65832ea41`,
`test_cuda_ipc.py` blob `256f016ab089ca18b076a55a2deacdd8febd6be8`,
`test_cuda_ipc_failures.py` blob `7b07af7929082333c0e68d1d7f1b0121ae36ab0e`.
Earlier same-day anchors for independent-stage `/v1/run`, NIXL stream fences, and
tracing remain applicable at this tip (production sources unchanged); only the NIXL
ordering **test** blob churned under #9392 as noted above.

**Coverage limits:** only the weight-sharing foundation above and the AGENTS /
canonical / release inventory re-checks were inspected; no upstream tests, CUDA IPC
hardware runs, worker/model integration, multi-node transport, or performance
measurement was executed. This pass supplies no new adjudicated defect/clean
calibration cases and makes no accuracy claim. It does not change candidate
selection, review authority, daily capacity, publication rules, or owner
approval-loop gates.

### Local maintenance validation and boundaries

Personal main before this update: `1337787d32b783767d6196f2166877f595c6f3e2`.
All 13 open personal-skill PRs were enumerated (13 + empty page). PR6 remains at
`68d7b38df04c382e9e51c9fde28428181d3bc5a8`; PR17 remains at
`f01a5df38f337e65d80f420e6b22e0b30a5237af`. Their complete file scopes
(4 and 18 files, each followed by an empty page) were checked for overlap.
Neither proposal nor its human edits were imported, overwritten, merged or closed.

Only this maintenance supplement changes. Selection behavior and fixtures remain
unchanged: 37 Omni selection/corpus/packaging tests and all 265 repository offline
unittests pass. The existing two defect families/four bounded outcomes retain
12 unique pinned source files, re-fetched and matched to both Git blob and
SHA-256 identities. Frontmatter (24 skill entrypoints), scoped local links,
JSON manifests, source pins, Python syntax, installer routing and shell syntax,
and diff whitespace were checked. Validation used blob-verified text files;
unrelated presentation binaries were not materialized or tested. No live daily
queue, delivery checkpoint, approval-loop quota, review cadence, upstream code,
or personal-computer installation changed. Hosted checks are recorded separately
after publication, not inferred from local results.


## Previous bounded audit, 2026-11-02 Asia/Shanghai (earlier pin)

- Frozen upstream main:
  [`9a095b910a66a9243c00af17607c55ce4fdcb938`](https://github.com/vllm-project/vllm-omni/commit/9a095b910a66a9243c00af17607c55ce4fdcb938).
  The [prior-pin
  comparison](https://github.com/vllm-project/vllm-omni/compare/f97686a9c33a5a2c3a16ee137878999cd4d78746...9a095b910a66a9243c00af17607c55ce4fdcb938)
  contains 162 commits, fully paginated as 100 + 62 + 0. GitHub returned the maximum 300
  comparison files; this is a bounded contract/source audit, **not** an exhaustive
  changed-file or PR review.
- Release inventory was fully paginated (32 + 0). Latest stable
  [v0.32.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.32.0), published
  2026-10-28 10:10:49 UTC, resolves annotated tag
  `151b80ecfb0184d408ab206e0bafd73aad7a5e51` to commit
  `5917730a4b02aedb44d374173cdc1b10484ccd52`. The release-to-main comparison is
  **diverged**, 277 commits ahead / 16 behind (main-ahead commits paginated 100 + 100 + 77
  + 0), not a simple release ancestor. The three pointers below are main-only relative to
  this exact stable tag: its untruncated tree lacks `serving_run.py` and `tracing.py`, and
  its NIXL source lacks the new stream fences.
- Re-read pinned `AGENTS.md`, `CONTRIBUTING.md`, `docs/contributing/ci/lessons.md`,
  canonical `.claude/skills/review-pr/SKILL.md`, and its references
  `process/review-routing.md`, `process/design-contracts.md`,
  `features/runtime-stage-execution.md`, `features/communication.md`,
  `modules/omni-connector.md`, `modules/observability.md`, `modules/entrypoints.md`, and
  `checks/tests-docs-checklist.md`. Canonical skill remains blob
  `96e9116e1c902e7197130d44fdfe9584ca1d4c34`, SHA-256
  `23ff085a2e6e00bcae644217adb43c94432d773e78d13e124f33b3283af77a53`; no canonical
  checklist replacement is needed.

### New source-discovery pointers

1. **Experimental independent-stage execution — opt-in, trusted callers, not an ordinary
   OpenAI request path.** [#6883](https://github.com/vllm-project/vllm-omni/pull/6883)
   adds one-stage-per-call `/v1/run`: the [documented gate and trust
   boundary](https://github.com/vllm-project/vllm-omni/blob/9a095b910a66a9243c00af17607c55ce4fdcb938/docs/features/independent_stage_execution.md#L1-L10)
   require `VLLM_OMNI_ENABLE_RUN_ENDPOINT=1`; otherwise the endpoint returns 400.
   [Downstream
   validation](https://github.com/vllm-project/vllm-omni/blob/9a095b910a66a9243c00af17607c55ce4fdcb938/vllm_omni/entrypoints/openai/serving_run.py#L99-L119)
   requires the encoded payload's receiver to match the requested stage and rejects
   downstream `sampling_params`. Follow input/output ownership and the disabled path when
   this route changes; do not assume ordinary preprocessing/postprocessing or async-chunk
   support. [API
   fixtures](https://github.com/vllm-project/vllm-omni/blob/9a095b910a66a9243c00af17607c55ce4fdcb938/tests/entrypoints/openai_api/test_serving_run.py#L127-L206)
   cover malformed inputs, receiver mismatch, stage parameters, and environment gating,
   but are not real multi-stage hardware execution evidence.
2. **NIXL producer/receiver stream ordering is scoped to the caller's current streams.**
   [#9422](https://github.com/vllm-project/vllm-omni/pull/9422) introduces
   [_wait_for_stream_writes](https://github.com/vllm-project/vllm-omni/blob/9a095b910a66a9243c00af17607c55ce4fdcb938/vllm_omni/distributed/omni_connectors/connectors/nixl_connector.py#L47-L56)
   before producer registration and receiver READ. [The design
   note](https://github.com/vllm-project/vllm-omni/blob/9a095b910a66a9243c00af17607c55ce4fdcb938/docs/design/feature/omni_connectors/nixl_connector.md#L39-L45)
   explains both producer writes and reused receive allocation hazards; writes on other
   streams remain the caller's responsibility. Inspect buffer lifetime and actual
   producer-stream ownership rather than treating one synchronization as a universal
   fence. [Ordering
   fixtures](https://github.com/vllm-project/vllm-omni/blob/9a095b910a66a9243c00af17607c55ce4fdcb938/tests/distributed/omni_connectors/test_nixl_connector.py#L551-L603)
   assert per-device fencing and ordering using stubs; they do not establish CUDA/RDMA
   correctness.
3. **OpenTelemetry spans describe orchestration lifetime, not kernel timing or client
   receipt.** [#8836](https://github.com/vllm-project/vllm-omni/pull/8836) adds [opt-in
   tracing and documented span
   semantics](https://github.com/vllm-project/vllm-omni/blob/9a095b910a66a9243c00af17607c55ce4fdcb938/docs/usage/metrics.md#L137-L165).
   No endpoint flag means tracing stays disabled. Pipeline/stage lifetimes include
   orchestration waits and transfers; first-output timing records the orchestrator's
   observation, not delivery to a client. Follow [trace-context and terminal-state
   ownership](https://github.com/vllm-project/vllm-omni/blob/9a095b910a66a9243c00af17607c55ce4fdcb938/vllm_omni/tracing.py)
   across HTTP, executor, pipeline, session, and turn boundaries. [Unit
   fixtures](https://github.com/vllm-project/vllm-omni/blob/9a095b910a66a9243c00af17607c55ce4fdcb938/tests/engine/test_tracing.py)
   cover disabled dependencies, success/cancel/error cleanup, first-output deduplication,
   session overlap, and keep-alive request-parent isolation; [realtime
   fixtures](https://github.com/vllm-project/vllm-omni/blob/9a095b910a66a9243c00af17607c55ce4fdcb938/tests/entrypoints/openai_api/test_realtime_tracing.py)
   cover session parent/outcome cleanup. These are source-inspected tests, not measured
   tracing overhead or executed model evidence.

Source identity anchors: `serving_run.py` blob `83aaf71fb8954e54e435246cb5e27f9bf177c053`;
NIXL connector blob `1d70703b725dc6b3f160408bc5ed5e6f13cc5792`; `tracing.py` blob
`b7bade58566a7c6e3b66413f3e0c6fbbae5632b2`. The selected test sources are
`test_serving_run.py` blob `afd6af3f428ce2d7d2862c22bfebec90329c4048`,
`test_nixl_connector.py` blob `cde697acee35ab3ae2cacfbee8e8a073253543bf`,
`test_tracing.py` blob `aa016823390bf8fba87a5840f8c1ea2d4d5259c5`, and
`test_realtime_tracing.py` blob `21963c8cebb783b35a18461baa52036ddefe37c0`.

**Coverage limits:** only the three contracts above and relevant source/test sections were
inspected; no upstream tests, model inference, device ordering, multi-node transport,
tracing exporter deployment, or performance measurement was executed. This pass supplies
no new adjudicated defect/clean calibration cases and makes no accuracy claim. It does not
change candidate selection, review authority, daily capacity, publication rules, or owner
approval-loop gates.

### Local maintenance validation and boundaries

Personal main before this update: `e90c2f5ae39be7182fb1c39037f90d78c9871032`.
All 13 open personal-skill PRs were enumerated (13 + empty page). PR6 remains at
`68d7b38df04c382e9e51c9fde28428181d3bc5a8`; PR17 remains at
`f01a5df38f337e65d80f420e6b22e0b30a5237af`. Their complete file scopes
(4 and 18 files, each followed by an empty page) were checked for overlap.
Neither proposal nor its human edits were imported, overwritten, merged or closed.

Only this maintenance supplement changes. Selection behavior and fixtures remain
unchanged: 37 Omni selection/corpus/packaging tests and all 265 repository offline
unittests pass. The existing two defect families/four bounded outcomes retain
12 unique pinned source files, re-fetched and matched to both Git blob and
SHA-256 identities. Frontmatter (24 skill entrypoints), scoped local links,
JSON manifests, source pins, Python syntax, installer routing and shell syntax,
and diff whitespace were checked. Validation used blob-verified text files;
unrelated presentation binaries were not materialized or tested. No live daily
queue, delivery checkpoint, approval-loop quota, review cadence, upstream code,
or personal-computer installation changed. Hosted checks are recorded separately
after publication, not inferred from local results.


## Previous bounded audit, 2026-10-26 Asia/Shanghai

Upstream main was frozen at [f97686a9c33a5a2c3a16ee137878999cd4d78746](https://github.com/vllm-project/vllm-omni/commit/f97686a9c33a5a2c3a16ee137878999cd4d78746).
The [9-commit delta](https://github.com/vllm-project/vllm-omni/compare/f7d012bf3c2f63468a76b86acef5e5033872f7f5...f97686a9c33a5a2c3a16ee137878999cd4d78746)
was enumerated as one page of 9 commits followed by an empty page (71 files).
Targeted source inspection below is not a review of all changed code. The
published release set was re-read: latest stable remains
[v0.30.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.30.0)
(tag `a8576ccb725c4e21cd13c3eb5f9a546b21149d2b`); latest prerelease remains
[v0.32.0rc1](https://github.com/vllm-project/vllm-omni/releases/tag/v0.32.0rc1)
(tag `da572cddb38383deae9caef33b8d490e292ef071`). Ancestry comparisons place all
nine commits after that prerelease tag. Treat these as main-only observations.

The [canonical skill](https://github.com/vllm-project/vllm-omni/blob/f97686a9c33a5a2c3a16ee137878999cd4d78746/.claude/skills/review-pr/SKILL.md)
was re-resolved at this tip and remains unchanged: Git blob
`96e9116e1c902e7197130d44fdfe9584ca1d4c34`. AGENTS, CONTRIBUTING, lessons, and
`.claude/skills/review-pr/` paths are absent from the 71-file delta. CosyVoice3
benchmark voice lists, ROCm/AMD nightly CI filters, and the WeChat QR asset are
out of scope for rediscovery pointers here.

### Changed contracts to rediscover at the target

- Generation-stage post-warmup memory (#5180): at readiness and on remote
  replica attachment the orchestrator
  [RPCs `get_stage_post_warmup_memory_stats` and publishes](https://github.com/vllm-project/vllm-omni/blob/f97686a9c33a5a2c3a16ee137878999cd4d78746/vllm_omni/engine/orchestrator.py#L568-L618)
  static rank-0 PyTorch allocator bytes into
  `vllm_omni:stage_post_warmup_memory_{allocated,reserved}_bytes`. Qwen3-TTS
  Code2Wav supplies the snapshot; NPU workers return `None`. Values are captured
  after decoder graph warmup during load, before KV allocation, and do not track
  request-time use. Membership install was renamed to
  [`install_membership_handlers`](https://github.com/vllm-project/vllm-omni/blob/f97686a9c33a5a2c3a16ee137878999cd4d78746/vllm_omni/engine/membership_controller.py#L296-L308)
  with a `replica_added_callback`; detachment/shutdown removes process-local
  series while multiprocess Prometheus storage can retain removed labels. See the
  [design section](https://github.com/vllm-project/vllm-omni/blob/f97686a9c33a5a2c3a16ee137878999cd4d78746/docs/design/metrics.md#L278-L341).
  Do not treat a scrape after attach as proof of request-time memory, and do not
  treat process-local removal as multiprocess cleanup.
- Diffusion speech request contracts (#8685, #8882):
  [`num_inference_steps` must be a positive integer](https://github.com/vllm-project/vllm-omni/blob/f97686a9c33a5a2c3a16ee137878999cd4d78746/vllm_omni/entrypoints/openai/serving_speech.py#L2643-L2662)
  (bool/non-integral float rejected) and `guidance_scale` must be a finite
  number. Diffusion serving now tracks
  [`served_model_names`](https://github.com/vllm-project/vllm-omni/blob/f97686a9c33a5a2c3a16ee137878999cd4d78746/vllm_omni/entrypoints/openai/serving_speech.py#L586-L601)
  and returns
  [404 `NotFoundError`](https://github.com/vllm-project/vllm-omni/blob/f97686a9c33a5a2c3a16ee137878999cd4d78746/vllm_omni/entrypoints/openai/serving_speech.py#L2789-L2793)
  for an unknown `request.model`. Trace factory wiring together with the create
  path; a 400 validation failure is not interchangeable with model-not-found.
- MiniCPM-o Code2Wav Stage-2 diagnostics (#9370): opt-in
  [`VLLM_OMNI_CODE2WAV_WATCHDOG_TIMEOUT_S`](https://github.com/vllm-project/vllm-omni/blob/f97686a9c33a5a2c3a16ee137878999cd4d78746/docs/configuration/environment_variables.md#L97)
  enables a
  [daemon watchdog](https://github.com/vllm-project/vllm-omni/blob/f97686a9c33a5a2c3a16ee137878999cd4d78746/vllm_omni/model_executor/models/minicpmo_4_5/code2wav_watchdog.py#L90-L140)
  that reports phase, bounded details, and the owner-thread stack once per
  stalled operation and **never interrupts** it. Unset or `<=0` disables; invalid
  values raise at model startup. A watchdog log is diagnostic evidence, not a
  correctness fix or a substitute for resolving the hang.
- MiniMax-H3 / chunked MP4 output metadata (#9074): video metadata may carry
  [`frame_counts`](https://github.com/vllm-project/vllm-omni/blob/f97686a9c33a5a2c3a16ee137878999cd4d78746/vllm_omni/outputs/output_metadata.py#L124-L127);
  [`valid_frame_counts`](https://github.com/vllm-project/vllm-omni/blob/f97686a9c33a5a2c3a16ee137878999cd4d78746/vllm_omni/outputs/output_metadata.py#L221-L228)
  requires a list/tuple of builtin positive `int`s aligned to the encoded batch
  (numpy ints, bools, and scalars fail). Chunked sessions can
  [`start` encoders before the first video chunk](https://github.com/vllm-project/vllm-omni/blob/f97686a9c33a5a2c3a16ee137878999cd4d78746/vllm_omni/diffusion/utils/chunked_video.py)
  and optionally encode AAC first. Do not treat shape alone as encoded frame
  counts, and do not assume eager-start changes timestamps without checking the
  session tests. No CUDA, model, serving, performance or waveform validation ran
  in this maintenance audit.

### Local maintenance validation and boundaries

Personal main before this update: `554f2b207243c1edb681626d81f9924b9495ba79`.
All 13 open personal-skill PRs were enumerated; PR6 at
`68d7b38df04c382e9e51c9fde28428181d3bc5a8` and PR17 at
`f01a5df38f337e65d80f420e6b22e0b30a5237af` remain open and untouched. Their
proposed entrypoint/routing changes were not imported or overwritten.

Selection scripts and fixtures are unchanged on this pass. Offline unittests:
37 Omni selection/corpus/packaging tests and 254 tests in the full personal-
repository suite pass under `PYTHONDONTWRITEBYTECODE=1`. Frontmatter, scoped
local links, source pins, JSON manifests, Python syntax, install routing and
diff whitespace were checked. The existing two adjudicated defect/fix pairs
retain four bounded outcomes; all 12 unique pinned corpus source files were
re-fetched and matched against Git blob and SHA-256 identities. No new reviewer
accuracy measurement is claimed. No live PR queue, delivery checkpoint, active
approval-loop quota, review cadence, or upstream repository was changed;
source-inspected upstream tests were not executed.

## Previous bounded audit, 2026-10-26 Asia/Shanghai

Upstream main was frozen at [f7d012bf3c2f63468a76b86acef5e5033872f7f5](https://github.com/vllm-project/vllm-omni/commit/f7d012bf3c2f63468a76b86acef5e5033872f7f5).
The [155-commit delta](https://github.com/vllm-project/vllm-omni/compare/1c0bde507dfbffd25b32f6092dbe4526c945b7dd...f7d012bf3c2f63468a76b86acef5e5033872f7f5)
was enumerated in pages of 100 + 55, followed by an empty page. The compare file
list is capped at 300; the observations below are targeted source inspection,
not a review of all changed code. The 31 published release entries were read:
latest stable remains [v0.30.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.30.0)
(2026-09-25); [v0.32.0rc1](https://github.com/vllm-project/vllm-omni/releases/tag/v0.32.0rc1)
(2026-10-19) is a prerelease. Its tag resolves to
`da572cddb38383deae9caef33b8d490e292ef071`; ancestry comparisons place all three
changes below after that tag. Treat these as main-only observations.

The [canonical skill](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/.claude/skills/review-pr/SKILL.md)
was read in full and remains unchanged: Git blob
`96e9116e1c902e7197130d44fdfe9584ca1d4c34`, exact-byte SHA-256
`23ff085a2e6e00bcae644217adb43c94432d773e78d13e124f33b3283af77a53`.
[AGENTS](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/AGENTS.md),
[contribution instructions](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/CONTRIBUTING.md),
[lessons](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/docs/contributing/ci/lessons.md), and the canonical AR-runtime,
cache-management, runtime-stage-execution and test-evidence references were read
at this same revision. These pointers supplement, not replace, the live
canonical contracts.

### Changed contracts to rediscover at the target

- Thinker CPU offload uses opt-in LMCache to store KV **and hidden states**,
  not vLLM's OffloadingConnector; the same stage's GPU prefix cache must be off.
  The [recipe and limitation](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/docs/configuration/kv_offload.md#L94-L112)
  explicitly warn that independent HS eviction can leave a KV hit without its
  prefix conditioning. The [restore implementation](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/vllm_omni/worker/lmcache_model_runner_mixin.py#L263-L338)
  checks every required layer, logs and skips all HS prepend on an incomplete
  hit; this is not a scheduler fallback that recomputes the prefix. Increasing
  the HS pool is a mitigation, not a correctness guarantee. Trace both tiers
  and the pooler consumer; do not treat successful KV restoration as proof of
  complete downstream input. The [hit/cold test](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/tests/engine/test_kv_offload_hit_vs_cold.py#L61-L105)
  is hardware-dependent and explicitly delegates waveform assertions elsewhere;
  it was inspected, not executed here.
- Native AR stages declaring `recompute_preemption="fail"` now
  [finish once with ERROR and free request/KV state](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/vllm_omni/core/sched/omni_scheduler_mixin.py#L559-L621)
  instead of replaying decode state that token IDs cannot reconstruct. Explicit
  prefix-cache reset retains a scoped resume exception; the shared stale-output
  flag alone is not that exception. The [production-scheduler tests](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/tests/core/sched/test_omni_recompute_preemption.py#L104-L179)
  cover terminal cleanup, auxiliary-output notification, allow-mode requeue,
  reset resume and reset-scope cleanup. These are source-inspected tests, not
  executed results.
- Thinker prefix caching now defaults on for the
  [Qwen3 CUDA V1 turn profile](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/vllm_omni/deploy/qwen3_omni_moe.yaml#L32-L40)
  and [MiniCPM-o CUDA V1 turn profile](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/vllm_omni/deploy/minicpmo_4_5_turn.yaml#L5-L25),
  not universally. Inspect platform overrides and the separate
  [MRv2](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/vllm_omni/deploy/qwen3_omni_moe_mrv2.yaml#L35-L39)
  and [duplex](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/vllm_omni/deploy/qwen3_omni_duplex.yaml#L1-L7)
  profiles, which retain disabled defaults. The [startup-projection assertion](https://github.com/vllm-project/vllm-omni/blob/f7d012bf3c2f63468a76b86acef5e5033872f7f5/tests/e2e/offline_inference/test_qwen3_omni.py#L109-L117)
  compares resolved platform configuration rather than assuming every platform
  enables the cache. No CUDA, model, serving, performance or waveform validation
  ran in this maintenance audit.

### Local maintenance validation and boundaries

Personal main was `5092324859dea6f75e1a689a076665ba52928ca8`.
All 13 open personal-skill PRs were enumerated (13 + empty page); PR6 at
`68d7b38df04c382e9e51c9fde28428181d3bc5a8` and PR17 at
`f01a5df38f337e65d80f420e6b22e0b30a5237af` were inspected for overlap.
Their proposed entrypoint/routing changes were not imported or overwritten.

This pass corrects case-sensitive repository history accounting in the Omni-only
selection adapter. The new regression methods fail on the prior helper and pass
on the candidate; 33 selection, three corpus and one packaging tests pass, with
254 tests passing in the full offline personal-repository suite. An independent
read-only pass reran both suites. Frontmatter, scoped local links, source pins,
JSON manifests, Python/shell syntax, install routing and diff whitespace were
checked. The existing two adjudicated defect/fix pairs retain four bounded
outcomes; all 12 unique pinned corpus source files were re-fetched and checked
against Git blob and SHA-256 identities. No new reviewer accuracy measurement
is claimed. No live PR queue, delivery checkpoint, active approval-loop quota,
review cadence, or upstream repository was changed; source-inspected upstream
tests were not executed.

## Previous bounded audit, 2026-10-19 Asia/Shanghai

Personal main before this update: `8a8d071ffef45b3242d61c648f18b714a1a6c99e`.
Upstream main was frozen at
[1c0bde507dfbffd25b32f6092dbe4526c945b7dd](https://github.com/vllm-project/vllm-omni/commit/1c0bde507dfbffd25b32f6092dbe4526c945b7dd).
The [153-commit delta](https://github.com/vllm-project/vllm-omni/compare/198c2105930bd1bac0b0966ffd0997cdd84d4790...1c0bde507dfbffd25b32f6092dbe4526c945b7dd)
was enumerated in two pages (100 + 53); source inspection below is targeted,
not a review of all changed code. Latest published stable remains
[v0.30.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.30.0)
(2026-09-25). The following main-only observations do not establish release behavior.

The [canonical skill](https://github.com/vllm-project/vllm-omni/blob/1c0bde507dfbffd25b32f6092dbe4526c945b7dd/.claude/skills/review-pr/SKILL.md)
was read in full: Git blob `96e9116e1c902e7197130d44fdfe9584ca1d4c34`,
exact-byte SHA-256 `23ff085a2e6e00bcae644217adb43c94432d773e78d13e124f33b3283af77a53`.
Current AGENTS, contribution instructions, lessons, routing, runtime-stage and
test-evidence references were read at this same revision. All 13 open personal
repository PRs were enumerated, followed by an empty page. PR6 and PR17 remain
at their previously recorded heads; their file scopes were inspected, but no
proposal content or human edits were imported or overwritten.

### Changed defaults and ownership to rediscover at the target

- [Event-driven orchestration](https://github.com/vllm-project/vllm-omni/blob/1c0bde507dfbffd25b32f6092dbe4526c945b7dd/vllm_omni/engine/orchestrator.py#L89-L109)
  is now the default; `VLLM_OMNI_EVENT_DRIVEN_ORCH=0` selects the legacy polling
  loop. The [focused tests](https://github.com/vllm-project/vllm-omni/blob/1c0bde507dfbffd25b32f6092dbe4526c945b7dd/tests/engine/test_orchestrator_event_driven.py#L74-L100)
  cover unset/opt-out dispatch. For related changes, inspect reader reconciliation,
  output draining and shutdown as well as both loop paths. This inspection did
  not run those upstream tests or measure latency.
- Prefix-cache ownership is split between the
  [manager](https://github.com/vllm-project/vllm-omni/blob/1c0bde507dfbffd25b32f6092dbe4526c945b7dd/vllm_omni/core/prefix_cache/manager.py#L3-L14)
  (request/slot identity, scheduling and state lock) and the
  [controller](https://github.com/vllm-project/vllm-omni/blob/1c0bde507dfbffd25b32f6092dbe4526c945b7dd/vllm_omni/core/prefix_cache/controller.py#L3-L20)
  (staging, byte budget, copy queues and CPU-pool committer). Trace the live write
  handle and release path across both; do not treat a manager-only diff as proof
  that asynchronous copy ownership is unchanged. CPU eager checks cannot prove
  CUDA transfer ordering or device-memory cleanup.
- [Local replica pinning](https://github.com/vllm-project/vllm-omni/blob/1c0bde507dfbffd25b32f6092dbe4526c945b7dd/vllm_omni/engine/stage_pool.py#L482-L501)
  explicitly rejects unavailable/conflicting pins rather than selecting a fallback;
  session reservations belong to the duplex placement owner, not the per-request
  affinity ledger. Keep these lifetimes distinct when routing a session change.

### Operating-guide boundaries and validation

The new [maintainer operations guide](https://github.com/vllm-project/vllm-omni/blob/1c0bde507dfbffd25b32f6092dbe4526c945b7dd/docs/contributing/ci/pr_merge_loop.md)
and [lessons](https://github.com/vllm-project/vllm-omni/blob/1c0bde507dfbffd25b32f6092dbe4526c945b7dd/docs/contributing/ci/lessons.md)
distinguish contributor local repair evidence from maintainer CUDA admission.
They are not a replacement for this explicitly configured ten-PR selection
contract, a live authorization, or a reason to change another loop's cadence,
quotas or permissions. Resolve current explicit owner settings separately from
dated operating-guide defaults; do not copy those settings into this loader.

All 249 personal-repository offline unittests passed, including the existing
31 selection fixtures, three corpus checks and Omni packaging test. Twelve
unique historical corpus sources were re-fetched and matched to their stored
Git blob and SHA-256 identities. The two defect families/four bounded outcomes
are unchanged: no additional accuracy sample or reviewer-quality claim.
Frontmatter, local links, source pins, manifests/routing, installer behavior,
Python/shell syntax and diff whitespace were checked. No upstream hardware,
model, serving, performance tests or live daily-selection collector ran. Hosted
checks are recorded separately after publication, never inferred from offline tests.

## Previous bounded audit, 2026-10-12 Asia/Shanghai

Personal main was `6a601ccdac242143ee67b12008653dbc2e7969c1` before this update.
Upstream main is frozen at
[198c2105930bd1bac0b0966ffd0997cdd84d4790](https://github.com/vllm-project/vllm-omni/commit/198c2105930bd1bac0b0966ffd0997cdd84d4790).
The [133-commit delta](https://github.com/vllm-project/vllm-omni/compare/c9bee166fb0f0b250eb227df5d1455c03a0509a1...198c2105930bd1bac0b0966ffd0997cdd84d4790)
from the prior audited main was enumerated in two commit pages (100 + 33).
The compare file list was capped at 300; this is a targeted audit, not full
coverage of every changed file or all architecture/platform combinations.

### Source selection and version boundaries

The [canonical main skill](https://github.com/vllm-project/vllm-omni/blob/198c2105930bd1bac0b0966ffd0997cdd84d4790/.claude/skills/review-pr/SKILL.md)
was read in full: Git blob `5907e13f31245ac7063519108348ca6804d949cd`,
exact-byte SHA-256 `acdee5a45961d5f7b715a0d2f046f382dfa40d6607639d139863f405bf12566a`.
Its routing, runtime-stage and test-evidence references were read at the same
commit. PR8410 is still draft/open at `d29a35bb659a19eef5b520e85c449421a932b605`;
its proposed helpers/backend additions are not evidence that the existing main
skill is missing. Prefer the maintained main skill for ordinary reviews.
PR6 and PR17 remain open at the same heads recorded below; no proposal content
was imported or overwritten. All 12 open personal-repository PRs were enumerated,
with a following empty page; no overlapping branch was changed.

Latest published stable release is still [v0.30.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.30.0),
published 2026-09-25. Main's [CUDA container](https://github.com/vllm-project/vllm-omni/blob/198c2105930bd1bac0b0966ffd0997cdd84d4790/docker/Dockerfile.cuda#L1-L2)
now bases on vLLM 0.31.0 following [#8459](https://github.com/vllm-project/vllm-omni/commit/0b0d2d70090e1df820de95ef599e109981bf06d0).
Do not extrapolate main-only behavior into the released v0.30.0 package.
Read target metadata and hardware requirements again rather than treating any
prior audit's dependency versions or CPU test selectors as current.

### Newly sampled ownership boundaries

These pointers supplement source discovery, not the canonical review checklist:

- [Ray diffusion executor](https://github.com/vllm-project/vllm-omni/blob/198c2105930bd1bac0b0966ffd0997cdd84d4790/vllm_omni/diffusion/executor/ray_executor.py)
  and [its tests](https://github.com/vllm-project/vllm-omni/blob/198c2105930bd1bac0b0966ffd0997cdd84d4790/tests/diffusion/test_ray_executor.py),
  introduced by #7938: Ray owns actor placement/lifecycle while PyTorch owns
  collectives. Review both boundaries, including owned versus caller-provided
  placement-group cleanup. Mock actor tests do not prove multi-node execution.
- [Serving route matrix](https://github.com/vllm-project/vllm-omni/blob/198c2105930bd1bac0b0966ffd0997cdd84d4790/docs/serving/README.md#L147-L165),
  [connection implementation](https://github.com/vllm-project/vllm-omni/blob/198c2105930bd1bac0b0966ffd0997cdd84d4790/vllm_omni/entrypoints/openai/realtime/connection.py)
  and [Qwen3 turn-based tests](https://github.com/vllm-project/vllm-omni/blob/198c2105930bd1bac0b0966ffd0997cdd84d4790/tests/entrypoints/openai_api/test_qwen3_omni_realtime_websocket.py):
  generalized turn-based realtime (#8339) is distinct from continuous duplex.
  Resolve deployment mode, route/query and live handler together; the endpoint
  name alone does not establish duplex behavior.
- [MiniCPM-o duplex MRv2 profile](https://github.com/vllm-project/vllm-omni/blob/198c2105930bd1bac0b0966ffd0997cdd84d4790/vllm_omni/deploy/minicpmo_4_5_duplex_mrv2.yaml)
  and [configuration tests](https://github.com/vllm-project/vllm-omni/blob/198c2105930bd1bac0b0966ffd0997cdd84d4790/tests/config/test_minicpmo_4_5_duplex_mrv2_deploy.py),
  from #8536: explicitly opt-in CUDA profile, all three stages use V2, and listed
  non-CUDA platform overrides retain V1. Do not infer a global/default MRv2 switch
  or GPU correctness from configuration tests.

Validation: 20 current instruction/code/test/document files were materialized and
matched against the frozen Git tree; 12 unique historical corpus files were
re-fetched and matched against both stored Git blob and SHA-256 identities.
The same two historical defect families/four outcomes remain; no new accuracy
sample or performance result is claimed. All 224 personal-repository offline
unittests pass, including 31 selection tests, three corpus checks and one Omni
packaging test. The added fixture consumes a collector-proven covered ancestor
across older policies; it does not implement ancestry discovery. Frontmatter,
local/pinned links, routing, installability, Python syntax, shell syntax and diff
whitespace were checked. No upstream tests, inference, distributed actors,
GPU/NPU execution or live daily-selection collector were run. Hosted checks are
reported separately after publication, not inferred from these local tests.

## Sources and overlap, inspected 2026-10-05 Asia/Shanghai

- Personal main baseline: `ebec75972ddbf2076ff9be3ce16009b756b34423`
- Prior partial release audit: [v0.28.0 record in open PR17](https://github.com/hsliuustc0106/hsliuustc0106-skills/blob/f01a5df38f337e65d80f420e6b22e0b30a5237af/skills/update-vllm-omni-skills/references/release-status.md),
  pinned upstream `eb11446b7f2e30ca582f8aff3afe12e9a2e66f6c`
- Latest published stable release at inspection: [v0.30.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.30.0),
  published 2026-09-25, tag commit `a8576ccb725c4e21cd13c3eb5f9a546b21149d2b`.
  Current main is separately pinned at
  [c9bee166fb0f0b250eb227df5d1455c03a0509a1](https://github.com/vllm-project/vllm-omni/commit/c9bee166fb0f0b250eb227df5d1455c03a0509a1);
  main-only findings are not release compatibility claims
- [Source migration PR8410](https://github.com/vllm-project/vllm-omni/pull/8410)
  remains open. The audited proposed source is
  [d29a35bb659a19eef5b520e85c449421a932b605](https://github.com/vllm-project/vllm-omni/blob/d29a35bb659a19eef5b520e85c449421a932b605/.claude/skills/review-pr/SKILL.md),
  skill Git blob `7646f8eed0168bcde2b5589411a7cf920ad639a7`, exact-byte SHA-256
  `7e8b4250f013aa26299fd606d0aed9739192d1e217c323c2339ec0e6b5abf00d`.
  It preserves the canonical architecture routing and incorporates backend and
  target-version safeguards; this is draft-source use, not a merged-source claim
- [PR6](https://github.com/hsliuustc0106/hsliuustc0106-skills/pull/6)
  at `68d7b38df04c382e9e51c9fde28428181d3bc5a8` and
  [PR17](https://github.com/hsliuustc0106/hsliuustc0106-skills/pull/17)
  at `f01a5df38f337e65d80f420e6b22e0b30a5237af` remain open. This pass does not
  merge, replace, or import their older bundled checklist or release workflow

## Bounded coverage observations

The source's target-version/hardware preflight and live-code-over-stale-docs rules
remain appropriate. No new architecture mandate was justified. Three newer feature
owners are absent from its feature tables; use these audit pointers when checking
freshness, resolving the actual target's versions before applying any contract:

- Unified duplex [ownership design](https://github.com/vllm-project/vllm-omni/blob/c9bee166fb0f0b250eb227df5d1455c03a0509a1/docs/design/fullduplex.md)
  and [session tests](https://github.com/vllm-project/vllm-omni/blob/c9bee166fb0f0b250eb227df5d1455c03a0509a1/tests/engine/duplex/test_session_runner.py):
  [merged #7413](https://github.com/vllm-project/vllm-omni/commit/99ff4f307040e85ba99e849ef013fdee89525378)
  moved session authority into the engine rather than the API entrypoint
- Paged diffusion KV [manager](https://github.com/vllm-project/vllm-omni/blob/c9bee166fb0f0b250eb227df5d1455c03a0509a1/vllm_omni/diffusion/diffusion_kv/manager.py)
  and [tests](https://github.com/vllm-project/vllm-omni/blob/c9bee166fb0f0b250eb227df5d1455c03a0509a1/tests/diffusion/diffusion_kv/test_manager.py):
  [merged #7719](https://github.com/vllm-project/vllm-omni/commit/205aa01c7b8e8a135ca7498cd6e6cf60919ac4ec)
  enables optional cross-request prefix caching, despite the
  [design's stale disabled statement](https://github.com/vllm-project/vllm-omni/blob/c9bee166fb0f0b250eb227df5d1455c03a0509a1/docs/design/feature/diffusion_paged_kv_cache.md#L230-L234).
  Do not treat paged allocation as an approximate TeaCache/Cache-DiT cache
- NIXL [lifetime design](https://github.com/vllm-project/vllm-omni/blob/c9bee166fb0f0b250eb227df5d1455c03a0509a1/docs/design/feature/omni_connectors/nixl_connector.md),
  [shared payload contract](https://github.com/vllm-project/vllm-omni/blob/c9bee166fb0f0b250eb227df5d1455c03a0509a1/docs/design/feature/omni_connectors/stage_payload.md),
  and [active-DMA close regression](https://github.com/vllm-project/vllm-omni/blob/c9bee166fb0f0b250eb227df5d1455c03a0509a1/tests/distributed/omni_connectors/test_nixl_connector.py#L817-L884)
  distinguish transfer timeout from completed ownership release

Output materialization, parallel stage startup, and the current CUDA/L4 test lane
were also sampled; existing I/O, startup-cleanup, and hardware-selection guidance
covers them. The old offload documentation URL redirects correctly and does not
justify cosmetic churn. The upstream checklist was not edited.

## Calibration and limits

[Adjudicated cases](adjudicated-cases.json) retain pinned defect and corresponding
fixed-clean examples. Clean means that specific historical defect is absent, not
that the whole PR is correct or approved. Fixture validation is not a measured
reviewer precision/recall or accuracy claim.

The four outcomes are two purposively selected merged defect/fix pairs:
[PR8279](https://github.com/vllm-project/vllm-omni/pull/8279), typed-config realtime
dispatch (P1 on that supported route), and
[PR8453](https://github.com/vllm-project/vllm-omni/pull/8453), unnecessary layerwise
weight restoration during shutdown (P2; OOM/timing impact is workload-dependent).
The exact base/head source files were checked against Git blob and SHA-256 pins;
29 supporting source/document files were verified. These are historical examples,
not new findings on main, four independent samples, or a blinded evaluation.

Validation in this pass: 30 network-free selection tests, three corpus
grounding/severity/routing/mechanism checks, and one packaging test. The full
personal repository suite has 75 passing tests. The separately materialized,
blob-verified source helper suite has 11 passing offline tests with GitHub stubbed.
All 20 skill entrypoints passed frontmatter/scaffold validation; pinned source
links, local links, manifests, install routing, shell syntax, Python parsing and
whitespace were checked. Fixtures were rerun with `PYTHONDONTWRITEBYTECODE=1`
from a clean tree because the existing installer test enumerates generated bytecode.

The release-to-main history contains 601 commits; the compare API exposed only
300 file records. This was targeted public-source sampling, not an exhaustive
architecture audit. Full model/platform integration, serving, hardware, inference,
performance, and accuracy remain untested. No live daily queue was selected and
no real delivery checkpoint was changed. The offline adapter trusts collector
proof; it does not prove live pagination completeness or commit ancestry itself.
