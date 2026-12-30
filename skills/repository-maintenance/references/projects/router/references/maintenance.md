## Current bounded refresh, 2026-12-30 Asia/Shanghai

[Source manifest](audit-2026-12-30.json) inventories 45 commits and 288
changed paths since the December 23 audit. Main is
[`0c344fad`](https://github.com/vllm-project/router/commit/0c344fadbdd7c86bf0ff051bd49ced59a528581e);
the latest GitHub release remains
[v0.1.18.1](https://github.com/vllm-project/router/releases/tag/v0.1.18.1)
at `c8703ba0`, 79 commits behind. The GitHub release still has no attached
assets. [PyPI](https://pypi.org/project/vllm-router/0.1.18.1/) still lists
the same 0.1.18.1 manylinux x86_64 and aarch64 wheels and source archive
uploaded December 17. Listing files confirms publication metadata, not
their installability or runtime behavior. The following deltas are
main-only. The canonical review entrypoint
`.agents/skills/review-pr/SKILL.md` and its contract-check and scoring
references are unchanged. The serving-pipeline reference gained one
`grpc_epd_routing` row; that is not a second review checklist.

- [#658](https://github.com/vllm-project/router/pull/658) and
  [#659](https://github.com/vllm-project/router/pull/659) add
  `--session-affinity hard` and `soft`. The default remains `off`.
  Hard keeps a returning session on the worker that first served it.
  Soft keeps that pin while its load is below
  `ceil((sum(load)+1)/n)` over the healthy workers the request can still
  use, and otherwise places again with `--policy`. The pin is per model.
  Session identity prefers body `vllm_xargs.agentic_context`, then
  `agent_hint.session_id`, then the session headers, then
  `session_params.session_id` and `session_id`. User, tenant, request,
  correlation and trace ids do not create a pin. `kv_aware`,
  `sticky_least_loaded`, `consistent_hash`, `rendezvous_hash` and OpenAI
  mode log a warning and leave the pin off. In P/D, `--session-affinity`
  now pins both stages, where earlier builds ignored it. A stage flag can
  turn one stage off. Program turns and encoder requests are never pinned.
  P/D does not retry a failed turn on another worker. See the
  [session pin](https://github.com/vllm-project/router/blob/0c344fadbdd7c86bf0ff051bd49ced59a528581e/docs/load_balancing/README.md#L310).
  [#839](https://github.com/vllm-project/router/pull/839) keeps a soft
  retry on the pin that is current now, so fair share does not overwrite a
  pin a concurrent turn already moved. The retry attempt itself can still
  go to another healthy worker; the stored pin stays. Soft fair share must
  use one load sample per worker. The
  [regression](https://github.com/vllm-project/router/blob/0c344fadbdd7c86bf0ff051bd49ced59a528581e/src/session_affinity.rs#L1430)
  is source evidence, not a run performed by this audit.
- [#766](https://github.com/vllm-project/router/pull/766) lets stock vLLM
  with single-group full attention use Prefill bypass when Decode publishes
  its own KV events. No worker patch is required. Router sends the full
  request to D without `kv_transfer_params`. Thresholds apply to Router's
  estimate; if cached blocks are evicted before execution, D may recompute
  the whole prompt. Once dispatched to D, Router returns D's result and
  does not retry through P. HTTP vLLM 0.30.0 has no `/kv_event_sources`,
  so static event flags are required, and a live address alone does not
  enable bypass. Static gRPC sources, static hybrid layouts, EPD and IGW
  remain unsupported. See
  [stock bypass](https://github.com/vllm-project/router/blob/0c344fadbdd7c86bf0ff051bd49ced59a528581e/docs/load_balancing/kv_aware.md#L211).
- [#572](https://github.com/vllm-project/router/pull/572) adds experimental
  optional prefix history, off by default, behind
  `--kv-aware-completion-history`. It may break a tie only in regular
  colocated mode when every eligible worker has verified zero KV credit,
  preferring the longest matching prefix seen in the last 60 seconds.
  History never discounts the input cost, and a `history_hint` receipt
  still charges full Prefill with zero credited tokens. It needs at least
  two workers of the same model, intra-node DP size 1, and no IGW or
  Program scheduling. A second publisher rank disables history even if
  only rank 0 is subscribed. See
  [optional prefix history](https://github.com/vllm-project/router/blob/0c344fadbdd7c86bf0ff051bd49ced59a528581e/docs/load_balancing/kv_aware.md#L476).
- [#797](https://github.com/vllm-project/router/pull/797) delivers KV-aware
  Program scheduling for colocated and disaggregated serving, including
  static gRPC P/D. Static gRPC Program placement requires static
  `grpc://` URLs and NIXL pull, checks the served model and aliases, and
  cannot be combined with `--epd-config`. Service discovery, warm remote
  reads, LocalAppend and warm automatic TTL still require HTTP P/D.
  `kv_aware` binding requires `capacity_first_binding`. The queue timeout
  is one absolute deadline from registration through admission and P
  permit acquisition, including a retry; expiry returns 429 before a new
  attempt. [#814](https://github.com/vllm-project/router/pull/814) rejects
  a remote Program turn before it queues on a Prefill that is already
  unavailable. A warm-protocol turn returns 503 instead of joining that
  permit queue; a turn declined to the cold path still waits. See
  [static gRPC P/D](https://github.com/vllm-project/router/blob/0c344fadbdd7c86bf0ff051bd49ced59a528581e/docs/program_scheduling/pd-program-scheduling.md#L70).
- [#553](https://github.com/vllm-project/router/pull/553) adds Rust gRPC
  EPD for E+PD and E→P→D. The `Prompt.Media` handoff needs vLLM 0.36.0 or
  later. `--epd-config` refuses startup and later worker adds when a gRPC
  encoder or consumer is older, or when the engine version is empty or
  unreadable. If any media item cannot be featured, the whole request is
  sent raw. gRPC E→P→D cannot be combined with Program scheduling; gRPC
  E+PD can. `vllm serve --grpc-port` on v0.36 is the Rust Inference
  worker; `vllm serve --grpc` is the Python SMG server and is a different
  API. The documented v0.36 data-URI parse cost is a worker frontend cost,
  not a measured router result. See
  [EPD](https://github.com/vllm-project/router/blob/0c344fadbdd7c86bf0ff051bd49ced59a528581e/docs/epd.md#L9).
  Opt-in plaintext gRPC worker authentication now includes encoder URLs
  from `--epd-config`, still only for startup-configured transports.
- [#710](https://github.com/vllm-project/router/pull/710) adds parsed tool
  calls and reasoning on gRPC chat, in JSON and SSE. Unknown parsers
  return 400. Harmony models do not support parsed tools or reasoning on
  this path. Unsupported tool and constraint combinations return 400; an
  incompatible worker schema or parser returns 502. Without
  `--epd-config`, multimodal gRPC chat still returns 400.
  [#277](https://github.com/vllm-project/router/pull/277) makes tool
  function `parameters` optional, and Rust callers constructing
  `protocols::spec::Function` literals should add `strict: None`.
  [#545](https://github.com/vllm-project/router/pull/545) stops pulling
  `GenerateStream` when the SSE client stalls. Parsed streams use
  `--sse-forward-stall-timeout-secs` (default 120); plain streams use the
  request timeout. A stalled stream drains queued data before an error and
  has no `[DONE]`. See
  [capability boundaries](https://github.com/vllm-project/router/blob/0c344fadbdd7c86bf0ff051bd49ced59a528581e/docs/backend/grpc.md#L260).
- [#825](https://github.com/vllm-project/router/pull/825) sends a
  `/v1/completions` request with more than one prompt to Decode alone on
  HTTP P/D with NIXL pull, Mooncake, MooncakeV2 or MoRI-IO, instead of
  decoding later prompts from the first prompt's KV. NIXL push still uses
  the two-stage handoff. Mooncake and MoRI-IO WRITE can pair prompts by
  `transfer_id` on vLLM 0.36.0 and later; without a version check they
  take Decode-only. Program turns skip Prefill admission on that
  Decode-only path. A `prompt_embeds`-only body is still rejected because
  `CompletionRequest.prompt` is required.
- Other landed fixes need target-specific checks.
  [#799](https://github.com/vllm-project/router/pull/799) records a 2xx
  circuit-breaker success when the body ends, not at the headers, and
  ignores a stale outcome if the circuit opened again after the attempt
  was sent. A body dropped by the client is not a worker failure.
  [#672](https://github.com/vllm-project/router/pull/672) reads
  `power_of_two` load from vLLM `GET /load` (`server_load`). Stock vLLM
  returns zero unless `--enable-server-load-tracking` is on; an all-zero
  poll is discarded and local in-flight counts are used. `grpc://`
  workers have no `/load`.
  [#673](https://github.com/vllm-project/router/pull/673) honors configured
  `consistent_hash` `virtual_nodes`; `0` still means the historical 160.
  [#803](https://github.com/vllm-project/router/pull/803) keeps the
  round-robin position per model under `--enable-igw`.
  [#813](https://github.com/vllm-project/router/pull/813) reads KV layouts
  from per-layer specs on vLLM 0.36 when `distinct_specs` is absent, and
  still rejects incompatible mixed specs.
  [#817](https://github.com/vllm-project/router/pull/817) reads
  `router.vllm.ai/role` as `prefill` or `decode`; an unrecognized value
  is an error, and an absent annotation is left for the consumer to
  interpret.
  [#785](https://github.com/vllm-project/router/pull/785) clamps
  `min_tokens` to 1 on `/v1/responses` prefill.
  [#837](https://github.com/vllm-project/router/pull/837) reports ZMQ
  discovery bind errors during router startup instead of after waiting
  for registrations.
  [#763](https://github.com/vllm-project/router/pull/763) restored HTTP
  router compilation after concurrent merges and adds no new review
  contract.

Canonical review entrypoint and selector remain unchanged. A complete
117-open-PR scan found the `ready` label present and no open PR labeled
`High Priority`, so there is no High Priority + ready candidate. The 13
open personal-skills PRs do not change router paths. Skills PR #6 and
PR #17 heads are unchanged (`68d7b38` / `f01a5df`). No new adequacy or
accuracy sample was adjudicated. This is a partial source audit. No
upstream Rust/Python, live routing, GPU, NIXL/Mooncake transfer, package
installation or Docker artifact tests were run. Do not count inspected
mock/regression source as an executed test. Router main checks observed
during this pass were still queued or pending, so they are not passing
evidence.

## Historical bounded refresh, 2026-12-23 Asia/Shanghai


[Source manifest](audit-2026-12-23.json) inventories 34 commits and 166
changed paths since the December 16 audit. Main is
[`badbc0c8`](https://github.com/vllm-project/router/commit/badbc0c8b7116760d2c62b048e41bade45aa4463);
the latest GitHub release remains
[v0.1.18.1](https://github.com/vllm-project/router/releases/tag/v0.1.18.1),
34 commits behind. Unlike the prior audit, [PyPI](https://pypi.org/project/vllm-router/0.1.18.1/)
now lists both manylinux x86_64 and aarch64 wheels and a source archive
(uploaded December 17). The GitHub release still has no attached assets.
Listing files confirms publication metadata, not their installability or
runtime behavior. The following deltas are main-only.

- [#670](https://github.com/vllm-project/router/pull/670) joins external
  Mooncake Store events with worker KV placement. Check the pool's
  backend/tenant/namespace/group identity, all shard prefixes, restore rules
  and mixed-media capability; a RAM/disk tail does not establish a full
  restorable prefix across a hole. Store has no replay: reconnect or sequence
  gap invalidates previous coverage and only fresh observed writes count.
  Capacity exhaustion preserves tracked entries rather than admitting new
  ones. Test gap/clear/remove and stale admission, not just successful cache
  hits. See the [adapter](https://github.com/vllm-project/router/blob/badbc0c8b7116760d2c62b048e41bade45aa4463/src/kv_index/source/events/mooncake_store.rs)
  and [layout contract](https://github.com/vllm-project/router/blob/badbc0c8b7116760d2c62b048e41bade45aa4463/docs/load_balancing/kv_aware.md#L216-L254).
  [#649](https://github.com/vllm-project/router/pull/649),
  [#675](https://github.com/vllm-project/router/pull/675), and
  [#655](https://github.com/vllm-project/router/pull/655) distinguish live-frame
  age, sequence/recovery state, placement results and per-attempt decision
  receipts. A quiet source can be exact; a fresh rejected frame is not proof
  of repair. Unavailable receipt credit is null, not zero; it is an estimate,
  not worker-observed cache reuse. Keep bounded labels, reusable source
  metric slots and post-commit evidence separate from runtime latency.
- [#579](https://github.com/vllm-project/router/pull/579) adds opt-in
  NIXL-pull Prefill bypass for Decode's own verified cache. The
  [admission path](https://github.com/vllm-project/router/blob/badbc0c8b7116760d2c62b048e41bade45aa4463/src/routers/http/vllm_pd_router/prefill_bypass.rs#L265-L383)
  rechecks worker identity, idle occupancy and local KV revision when taking
  the reservation. Check single-text eligibility, strict suffix/token
  limits, freshness of capacity data and missing samples. P/D with EPD or
  IGW is not this feature. Only the typed local-prefill refusal permits a
  single split retry, before output; generic 422/transport failure must not
  cause speculative replay. Test P never dispatched on accepted bypass,
  release exactly once on refusal/drop, and both legs on split retry. Mock
  routes prove payloads/accounting rather than a physical NIXL transfer.
- [#444](https://github.com/vllm-project/router/pull/444) and
  [#469](https://github.com/vllm-project/router/pull/469) use remaining
  Prefill work from the Rust gRPC frontend to replace a request's existing
  token charge without adding occupancy. Preserve the initial estimate if
  there are no progress frames; progress after terminal release must not
  recreate a slot. Progress-only messages must not emit a client role/output
  or hide output in a combined message. [Prefill stream collection](https://github.com/vllm-project/router/blob/badbc0c8b7116760d2c62b048e41bade45aa4463/src/backend/grpc.rs#L274-L296)
  shares one absolute deadline and requires a finish frame; progress does
  not restart the timeout. The
  [documented expected minimum](https://github.com/vllm-project/router/blob/badbc0c8b7116760d2c62b048e41bade45aa4463/docs/load_balancing/kv_aware.md#L50)
  is Router 0.2.0/vLLM 0.37.0 with `--enable-prefill-progress`, not the
  published 0.1.18.1 package.
- [#470](https://github.com/vllm-project/router/pull/470) bounds the HTTP
  SSE forwarding queue to eight chunks, not eight bytes or bounded RSS.
  Verify a slow but reading client is not timed out by total stream duration,
  stalled readers stop the producer, client drop releases accounting, and
  an out-of-band terminal error follows already queued frames even when the
  queue is full. [#552](https://github.com/vllm-project/router/pull/552)
  cancels blocked EPD siblings on encoder or metadata failure, including
  the large fan-out path; backend transfer reclamation remains best-effort.
  [#390](https://github.com/vllm-project/router/pull/390) preserves upstream
  4xx/5xx on supported HTTP P/D paths despite unreadable error bodies; transport
  failures without status use 502/504. Post-200 stream failures are not clean EOF.
- [#601](https://github.com/vllm-project/router/pull/601) adds opt-in
  plaintext gRPC worker authentication. Default is no bearer; only
  startup-configured transports and their DP ranks can receive the shared
  key. Dynamic/IGW addresses must not extend that allowlist. Verify health,
  inference, control and P/D abort with both configured and unregistered
  workers, invalid ASCII metadata and no credential leakage. See
  [worker auth](https://github.com/vllm-project/router/blob/badbc0c8b7116760d2c62b048e41bade45aa4463/src/backend/auth.rs#L29-L110).
  Separately, [#600](https://github.com/vllm-project/router/pull/600)
  reconciles Pod registrations only after a completed relist, and
  [#591](https://github.com/vllm-project/router/pull/591) resolves Service
  EndpointSlices; track worker URL reuse, identity, partial relist failure
  and role changes rather than assuming a registration event is readiness.

Canonical review entrypoint and selector remain unchanged. A complete 105-open
PR scan found no High Priority + ready pair. No new adequacy or accuracy
sample was adjudicated. This is a partial source audit. No upstream
Rust/Python, live routing, GPU, NIXL/Mooncake transfer, package installation
or Docker artifact tests were run. Do not count inspected mock/regression
source as an executed test.

## Historical bounded refresh, 2026-12-16 Asia/Shanghai

[Source manifest](audit-2026-12-16.json) records 12 commits and 42 changed
paths since the prior audit. Main and the
[v0.1.18.1 tag](https://github.com/vllm-project/router/releases/tag/v0.1.18.1)
point to the same commit. That establishes source inclusion, not the
availability of PyPI wheels or Docker images.

- [#688](https://github.com/vllm-project/router/pull/688) adds automatic
  hybrid KV layout discovery for HTTP workers that expose a compatible
  runtime report. Review that the reported DP ranks, cache groups, block
  sizes and publisher topics describe the running workers; a successful HTTP
  request alone is not proof of usable KV scoring. Keep explicit-layout
  and unavailable-report coverage, and do not assume native gRPC gets the
  HTTP discovery path. See the [pinned layout contract](https://github.com/vllm-project/router/blob/c8703ba0c5835e23eae4ff36fd28a845e83e6b6f/docs/load_balancing/kv_aware.md#L25-L45).
- [#338](https://github.com/vllm-project/router/pull/338) gives NIXL an
  explicit per-request transfer ID. The two halves of one request must
  agree, while concurrent requests must differ. Check both P/D payloads,
  not only a successful completion, and keep MooncakeV2's behavior
  separate. The [pinned concurrency test](https://github.com/vllm-project/router/blob/c8703ba0c5835e23eae4ff36fd28a845e83e6b6f/src/routers/http/vllm_pd_router.rs#L8294)
  uses mock backends, not a live NIXL data-transfer run.
- [#721](https://github.com/vllm-project/router/pull/721) changes Ready P/D
  smokes to two GPUs. Treat these as smoke evidence, not a topology or
  performance matrix. [#715](https://github.com/vllm-project/router/pull/715)
  decouples x86_64 Docker tag publishing from ARM64, and
  [#722](https://github.com/vllm-project/router/pull/722) propagates PyPI
  upload failures. Verify the artifact and architecture independently;
  the GitHub Release has no attached assets.

The canonical review entrypoint and selector are unchanged. The complete
149-open-PR scan found no High Priority + ready candidate. This was a
partial source audit with no new adjudications or upstream runtime tests.

## Historical bounded refresh, 2026-12-09 Asia/Shanghai (later pin)

[Source identities](audit-2026-12-09-later.json) pin main at
[`1e693ab4`](https://github.com/vllm-project/router/commit/1e693ab45534a248d85d2a388a983fb6099c420f).
That tip is one commit and 19 changed paths after the earlier same-day pin
[`48382d93`](https://github.com/vllm-project/router/commit/48382d9372bfae65809adab3a63ab46830bc7747),
and 23 commits ahead of the
[v0.1.18 release tag](https://github.com/vllm-project/router/releases/tag/v0.1.18).
The GitHub Release still lists no uploaded assets; release publication alone
does not establish wheel availability. The change below is main-only.

- [#564](https://github.com/vllm-project/router/pull/564) makes the HTTP
  prefix-preparation budget configurable. `--prefix-preparation-timeout-ms`
  defaults to 1000 and is bounded to 1–60000 milliseconds. One request's
  candidate HTTP workers share that deadline while preparing token IDs
  through `/render` or `/tokenize`, for `cache_aware` and `kv_aware`.
  The regular HTTP router and the P/D HTTP preparation call sites that
  previously passed a hardcoded one-second budget now pass this configured
  value. The default duration is unchanged; the classification of a miss
  is not. Probes still run at most eight at a time. The earlier pin seeded
  unfinished workers as `preparation_unavailable`. At this tip, a worker
  whose probe never starts, starts after the shared deadline, times out on
  the request, or finishes at or after the deadline is
  `preparation_timeout` and is skipped for cache scoring. A closed or
  otherwise failed transport remains `preparation_unavailable`. The
  per-request client timeout of five seconds is replaced by the remaining
  shared deadline, and the `/tokenize` fallback spends only what that
  deadline has left. A successful body decoded or normalized after the
  deadline is dropped instead of earning cache credit.
  The cache-aware note says HTTP workers that miss the shared deadline are
  routed by load. The unit test
  `cache_aware_keeps_prefix_placement_when_a_slow_render_fits_the_budget`
  uses mock HTTP workers: a budget shorter than a slow render loses the
  cached-prefix placement, and a longer budget restores it. That test is
  source evidence, not a run performed by this audit.
  Troubleshooting says alerts that match only `preparation_unavailable`
  miss slow workers. `preparation_timeout` is recorded in
  `vllm_router_kv_routing_inputs_total`, including `transport="pd"` and
  `transport="pd_decode"`, and in the `fallback` label of
  `vllm_router_pd_prefill_decisions_total`.
  The Python `RouterArgs` field is appended last so existing positional
  constructors keep their binding.
  Do not infer that gRPC direct token-id preparation uses this deadline,
  that the change is in v0.1.18, or that a latency result was measured.
  [Shared deadline](https://github.com/vllm-project/router/blob/1e693ab45534a248d85d2a388a983fb6099c420f/src/backend/preprocess.rs#L441-L519),
  [CLI flag](https://github.com/vllm-project/router/blob/1e693ab45534a248d85d2a388a983fb6099c420f/docs/cli_reference.md#L113),
  [KV-aware timeout note](https://github.com/vllm-project/router/blob/1e693ab45534a248d85d2a388a983fb6099c420f/docs/load_balancing/kv_aware.md#L43),
  and the [metric distinction](https://github.com/vllm-project/router/blob/1e693ab45534a248d85d2a388a983fb6099c420f/docs/load_balancing/kv_aware.md#L717).

The canonical `.agents/skills/review-pr/SKILL.md` and its contract-check
and scoring references are unchanged from the earlier same-day pin.
Earlier same-day notes on that canonical skill, the hard HTTP session pin,
KV prediction telemetry, and performance-runner snapshot preparation still
apply where they do not conflict with this preparation-budget change.

Both `High Priority` and `ready` still exist; the open High Priority search
returned no candidates. The selector and delivery checkpoint are unchanged.
The existing corpus covers two historical defect families and four correlated
outcomes; no new adjudications or upstream runtime tests were performed.
None of the 13 open personal-skills PR file lists overlaps this update.
Skills PR #6 and PR #17 heads are unchanged (`68d7b38` / `f01a5df`).

## Historical bounded refresh, 2026-12-09 Asia/Shanghai (earlier pin)

The [source manifest](audit-2026-12-09.json) inventories 20 commits and
198 changed paths since December 2. This is a **partial source audit**.
[Router main](https://github.com/vllm-project/router/commit/48382d9372bfae65809adab3a63ab46830bc7747) is
22 commits ahead of the
[v0.1.18 release tag](https://github.com/vllm-project/router/releases/tag/v0.1.18).
The GitHub Release does not list uploaded assets; release publication alone
does not establish wheel availability. The changes below are main-only.

- [#584](https://github.com/vllm-project/router/pull/584) puts the canonical
  review skill on main. Load the maintained skill at a pinned revision,
  and read the matching contract checks or scoring rubric only as needed.
  The earlier #336 proposal is no longer needed as a review source.
- [#643](https://github.com/vllm-project/router/pull/643) adds opt-in hard
  session pinning for regular HTTP with supported stateless policies.
  P/D and OpenAI modes leave it disabled; KV-aware affinity is separate.
  Review worker pin reuse and release on TTL/worker removal separately from
  load balancing for new sessions. [Server mode boundaries](https://github.com/vllm-project/router/blob/48382d9372bfae65809adab3a63ab46830bc7747/src/server.rs#L80-L108).
- [#533](https://github.com/vllm-project/router/pull/533) pairs predicted with
  observed cached-token counts only for comparable HTTP attempts. Streaming
  needs usage and clean EOF; native HTTP P/D attributes the count to selected
  Prefill after usable Decode completion. gRPC produces no pairs.
  Check exclusion reasons and denominators before comparing histograms.
  [Metric semantics](https://github.com/vllm-project/router/blob/48382d9372bfae65809adab3a63ab46830bc7747/docs/load_balancing/kv_aware.md#L622-L647).
- [#694](https://github.com/vllm-project/router/pull/694) prepares model
  snapshots in the router-policy runner. A prepared snapshot does not
  establish that replay ran or met a baseline; verify the executed cell and
  its artifact separately.

Both `High Priority` and `ready` still exist; the open High Priority search
returned no candidates. The selector and delivery checkpoint are unchanged.
The existing corpus covers two historical defect families and four correlated
outcomes; no new adjudications or upstream runtime tests were performed.
None of the 13 open personal-skills PR file lists overlaps this update.

## Historical bounded refresh, 2026-12-02 Asia/Shanghai

The [source manifest](audit-2026-12-02.json) inventories 26 commits and
133 changed paths since the November 25 pin
[8d4963c1](https://github.com/vllm-project/router/commit/8d4963c1699d0c53af5bdb665d47b6dbe6a8c166).
This is a **partial source audit** of
[Router main](https://github.com/vllm-project/router/commit/3b8c415c064c6f72b185a25c8dd731b4ae133354).
The latest published release is
[v0.1.18](https://github.com/vllm-project/router/releases/tag/v0.1.18)
at [c3a2c64c](https://github.com/vllm-project/router/commit/c3a2c64cbd5eeeef31c79f681757d6f2262b1d8e)
(published 6:32 PM Asia/Shanghai on 30 November). Twenty-four of those
commits are in the release. Main is 2 commits ahead:
[#555](https://github.com/vllm-project/router/pull/555) (runtime
architecture diagram) and
[#615](https://github.com/vllm-project/router/pull/615) (PD
disaggregated router-policy performance cases). The contracts below
are in v0.1.18 unless marked main-only. The prior seven unchanged main
source pins and the draft skill pin were re-hashed; seven existing main
pins have new exact-byte hashes at this tip; five new exact-byte pins
were added.

- [#517](https://github.com/vllm-project/router/pull/517) adds documented
  layout profiles for GPU HY4 Flash (vLLM `0.34.1rc0` or later,
  `tencent/Hy4-flash-FP8` or `tencent/Hy4-flash`) and Ascend A5 HY4
  Flash (the vLLM-Ascend recipe image). Sparse MLA and indexer groups
  use a full-prefix lookup with an explicit `tokens_per_state` ratio;
  do not treat the listed JSON as hardware acceptance. P/D for the A5
  profile documents `--kv-connector mooncake-v2` with vLLM-Ascend
  `MooncakeConnectorV2` in pull mode. HTTP render scoring may need
  `--enable-scale-out` on the worker. These pins are documentation
  and layout source, not a run we executed.
  [GPU HY4 profile](https://github.com/vllm-project/router/blob/3b8c415c064c6f72b185a25c8dd731b4ae133354/docs/load_balancing/kv_aware.md#L295) and the [A5 HY4 profile](https://github.com/vllm-project/router/blob/3b8c415c064c6f72b185a25c8dd731b4ae133354/docs/load_balancing/kv_aware.md#L519-L536).
- [#514](https://github.com/vllm-project/router/pull/514) can refuse a
  layout at worker registration when the reported hash algorithm
  disagrees with the expected one. A matching string is not proof that
  prefix reuse was verified on a live engine.
  [Hash mismatch helper](https://github.com/vllm-project/router/blob/3b8c415c064c6f72b185a25c8dd731b4ae133354/src/kv_index/layout/capabilities.rs#L81).
- [#622](https://github.com/vllm-project/router/pull/622) restructures
  replay and live application through batch helpers, including
  `reset_and_try_publish_from_live_batch`. The strict-recovery guard
  is unchanged in substance: after replay budget exhaustion, a fresh
  live connection is not itself strict-recovery proof; the strict path
  requires a worker-local clear before it resumes, and a live
  reconnect without a clear is `InvalidState`. Do not infer a general
  snapshot protocol or hardware recovery qualification.
  [Strict live re-entry](https://github.com/vllm-project/router/blob/3b8c415c064c6f72b185a25c8dd731b4ae133354/src/kv_index/source/events/event_stream.rs#L164-L173).
- [#592](https://github.com/vllm-project/router/pull/592) adds text-prompt
  support for regular gRPC `/v1/completions` through
  `EngineFrontend::prepare_completions`. Text is tokenized once
  outside policy and retry; `add_special_tokens` defaults to true
  (L0 applies; L1 prefix reuse only when it is false); an empty encode
  is a client 400. The HTTP route still serves one sequence and rejects
  a batch with 400; prepare may return one request per prompt in a
  batch, but fanning out is documented as Stage 3 and is not claimed
  here. The gRPC P/D route does not call this path; it still lowers
  through token-id-only `prepare_grpc_completion` and
  `prepare_token_ids`. This updates the November 25 #563 note for the
  regular gRPC pool only; do not infer P/D text-prompt support from
  those tests.
  [Regular completions prepare](https://github.com/vllm-project/router/blob/3b8c415c064c6f72b185a25c8dd731b4ae133354/src/backend/frontend.rs#L200-L215).
- [#636](https://github.com/vllm-project/router/pull/636) recognizes
  DeepSeek Harness headers when `program_scheduling_enable_key` is
  `auto`. `x-deepseek-harness-session-id` is Program/session
  identity; `x-deepseek-harness-user-id` may be sent but is not part
  of Program identity. Recognized schemas are not mixed. The DSH
  session header enables Program scheduling under `auto` and
  KV-aware affinity; standalone sticky, consistent-hash, and
  rendezvous-hash policies do not consume it. Canonical
  `vllm_xargs.agentic_context` still has precedence.
  [Compatibility identity](https://github.com/vllm-project/router/blob/3b8c415c064c6f72b185a25c8dd731b4ae133354/docs/program_scheduling/program-scheduling.md#L288).
- [#568](https://github.com/vllm-project/router/pull/568) adds
  `.agents/skills/program-ttl-tuning/SKILL.md` on main and in
  v0.1.18. It is a tuning procedure for Program scheduling and
  Progress-TTL on the internal-DP path and explicitly does not apply
  to PD-disaggregated deployments. It is not a substitute for the
  repository-owned review-pr skill, which remains only on draft #336.
  [Tuning skill scope](https://github.com/vllm-project/router/blob/3b8c415c064c6f72b185a25c8dd731b4ae133354/.agents/skills/program-ttl-tuning/SKILL.md#L70).
- [#581](https://github.com/vllm-project/router/pull/581) can send a
  configured Bearer key on trusted P/D worker health checks to
  startup, runtime, and dynamically added workers; with no key, no
  `Authorization` header is sent. The pinned tests sit behind the
  `cpu` and `ready` features and were not executed in this audit.
  [Health-auth tests](https://github.com/vllm-project/router/blob/3b8c415c064c6f72b185a25c8dd731b4ae133354/tests/worker_health_auth.rs#L121).
- [#615](https://github.com/vllm-project/router/pull/615) is
  **main-only**. It adds PD-disaggregated router_policy performance
  scenarios and updates the merged cases. The six named scenarios are
  `pd_merge_cache_aware`, `pd_merge_kv_aware`,
  `pd_merge_kv_aware_affinity` (c8) and `pd_disagg_cache_aware`,
  `pd_disagg_kv_aware`, `pd_disagg_round_robin` (c6). The README
  states that the 180-minute PD budget is provisional until measured
  on the four-L4 lane, and that the scenario module runs through
  nightly GPU replay jobs. This pin is test and harness source at the
  main tip, not a performance result we ran, and these bytes are not
  in v0.1.18.
  [Scenario module](https://github.com/vllm-project/router/blob/3b8c415c064c6f72b185a25c8dd731b4ae133354/tests/python/e2e/perf/router_policy/test_router_policy_scenarios.py).
- [#555](https://github.com/vllm-project/router/pull/555) is
  **main-only**. It adds the runtime architecture diagram under
  `docs/assets/`. This audit treats it as docs-only and does not
  derive a production behavior contract from the image.

The canonical skill and root `AGENTS.md` remain absent from main;
[PR336](https://github.com/vllm-project/router/pull/336) is still an open draft
at `3fa8e31e`, pinned separately. None of the 13 open personal-skills
proposals, including #6 and #17, overlaps these Router reference and
test paths. Heads of #6 and #17 are unchanged (`68d7b38` / `f01a5df`).
The catalog still has both `High Priority` and `ready`; no open
router PRs have `High Priority`, so none satisfy both. The selector
and delivery checkpoint are unchanged. The existing corpus remains two
historical defect families and four correlated outcomes, not
independent accuracy samples. No new adjudications, Rust/runtime runs,
hardware acceptance, or performance results are claimed.

## Historical bounded refresh, 2026-11-25 Asia/Shanghai

The [source manifest](audit-2026-11-25.json) is a **same-day tip refresh**
after the midnight pin
[159dcfcf](https://github.com/vllm-project/router/commit/159dcfcfcd717765d48b2ad24267f2a073d2501b).
It inventories 14 commits and 204 changed paths since the November 18 pin
(one commit and 47 paths since midnight). The prior 12 main source pins were
re-hashed unchanged, the draft skill pin is unchanged, and two new exact-byte
pins cover the #536 tests. This is a **partial source audit** of
[Router main](https://github.com/vllm-project/router/commit/8d4963c1699d0c53af5bdb665d47b6dbe6a8c166),
37 commits after the latest published release
[v0.1.17](https://github.com/vllm-project/router/releases/tag/v0.1.17).
The contracts below are main-only at this pin, except the separately pinned
draft skill.

- [#493](https://github.com/vllm-project/router/pull/493) supports both
  full-attention and hybrid event-backed layouts. Check the engine's verified
  group layout, full-width `sha256_cbor` hashes and input preparation on the
  specific worker. HTTP scoring needs worker rendering or supported simple
  Completion tokenization; without preparation the request can still route by
  load without rewriting the body. Hybrid P/D needs mode-specific pairing and
  should not be inferred to support Program scheduling.
  [Source and setup limits](https://github.com/vllm-project/router/blob/8d4963c1699d0c53af5bdb665d47b6dbe6a8c166/docs/load_balancing/kv_aware.md).
- [#531](https://github.com/vllm-project/router/pull/531) makes recovery state
  source-scoped. Test that a gap, stale lease, or replacement cannot leak
  credit from the old source. After replay budget exhaustion, a fresh live
  connection is not itself strict-recovery proof: the strict path requires a
  valid worker-local clear before it resumes. Do not infer a general snapshot
  protocol or hardware recovery qualification from this code.
  [Strict live re-entry](https://github.com/vllm-project/router/blob/8d4963c1699d0c53af5bdb665d47b6dbe6a8c166/src/kv_index/source/events/event_stream.rs#L127-L173).
- [#460](https://github.com/vllm-project/router/pull/460) makes exact input
  facts the default where prepared counts clear Engine settlement probation;
  unsupported, unverified, revoked or absent facts fall back to estimates.
  Exact means the forwarded input IDs, not output length, engine residency or
  an encoding-cache hit. Separately, [#546](https://github.com/vllm-project/router/pull/546)
  can apply a mature return-time TTL on regular HTTP; explicit request TTL
  wins, immature prediction uses the existing fitted TTL, output-length
  prediction stays observational, and P/D accepts only off or shadow. Keep
  optional `retention_value` repair separate when attributing perf results.
  [Program contracts](https://github.com/vllm-project/router/blob/8d4963c1699d0c53af5bdb665d47b6dbe6a8c166/docs/program_scheduling/program-scheduling.md).
- [#563](https://github.com/vllm-project/router/pull/563) extends gRPC P/D
  Completion to client-supplied token IDs. Check both legs and the Completion
  response shape; do not infer text-prompt support from those mock-worker
  tests. [#596](https://github.com/vllm-project/router/pull/596) excludes an
  abort finish from first-output notification; test generated output separately
  from prompt accounting, abort and terminal settlement.
  [P/D test source](https://github.com/vllm-project/router/blob/8d4963c1699d0c53af5bdb665d47b6dbe6a8c166/tests/rust/grpc_pd_routing.rs#L152-L198).
- [#593](https://github.com/vllm-project/router/pull/593) can skip Buildkite
  builds/tests for verified docs-only PR and merge-queue diffs. Scheduled,
  explicit nightly, ordinary branch pushes and unresolved comparisons take
  the full pipeline. A deliberate skip is not L1 or a successful runtime
  result. [Bootstrap guard](https://github.com/vllm-project/router/blob/8d4963c1699d0c53af5bdb665d47b6dbe6a8c166/.buildkite/scripts/skip_docs.py).
- [#536](https://github.com/vllm-project/router/pull/536) adds CPU integration
  tests for scheduling policies on the PD merge (colocated) deployment: one
  worker pool started with `--worker-urls`, without
  `--vllm-pd-disaggregation`. The cases cover power of two, round robin,
  random, consistent hash, cache aware, kv aware (including session affinity),
  and program scheduling, as a companion to `test_pd_disagg_routing.py`.
  Regular `/v1/completions` consistent_hash hashes the prompt text unless
  `X-Session-ID` is present; kv_aware without KV-cache data picks the fewest
  in-flight requests and breaks ties by position, so those merge cases overlap
  requests. The change is test and helper layout only; it does not modify
  router production code. The gRPC file documents itself as the in-process
  `grpc://` counterpart of that merge deployment and adds a header-session
  consistent_hash case plus overlapping kv_aware load. These pins are source
  evidence, not tests we executed.
  [Merge policy tests](https://github.com/vllm-project/router/blob/8d4963c1699d0c53af5bdb665d47b6dbe6a8c166/tests/python/integration/test_pd_merge_routing.py)
  and the [gRPC counterpart](https://github.com/vllm-project/router/blob/8d4963c1699d0c53af5bdb665d47b6dbe6a8c166/tests/rust/grpc_policy_routing.rs).

The canonical skill and root `AGENTS.md` remain absent from main;
[PR336](https://github.com/vllm-project/router/pull/336) is still an open draft,
pinned separately. None of the 13 open personal-skills proposals, including
#6 and #17, overlaps these Router reference and test paths. The selector and
delivery checkpoint are unchanged. The existing corpus remains two historical
defect families and four correlated outcomes, not independent accuracy samples.
No new adjudications, Rust/runtime runs, hardware acceptance, or performance
results are claimed.

## Historical bounded refresh, 2026-11-18 Asia/Shanghai

The [source manifest](audit-2026-11-18.json) inventories seven commits and 126
changed paths since the November 11 pin. This is a **partial source audit** of
[Router main](https://github.com/vllm-project/router/commit/92030879116e9fc94dfd5163e6c54b9c5ecb331b),
23 commits after the latest published release
[v0.1.17](https://github.com/vllm-project/router/releases/tag/v0.1.17).
The contracts below are main-only as of this audit.

- [#500](https://github.com/vllm-project/router/pull/500): sequential P/D can
  admit Prefill without charging Decode, then select and charge Decode after
  Prefill using refreshed candidates. Inspect both the policy capability and
  the connector handshake. Mooncake and eligible static NIXL can defer;
  discovered NIXL, cached NIXL push and MoRI-IO keep the admission pick.
  If Prefill reveals that KV targets the provisional Decode, commitment must
  stay there. Check cancellation/abandonment separately from successful
  commitment. The new gRPC re-selection tests use mock workers, not a live
  KV transfer.
- [#441](https://github.com/vllm-project/router/pull/441) adds Python integration
  tests around KV events, credit, namespace isolation and P/D selection.
  The harness drives Router and mock workers; a passing mock test is not
  validation of live model behavior or hardware KV migration.
- [#589](https://github.com/vllm-project/router/pull/589) configures separate
  nightly Rust unit/integration LCOV artifacts. The script preserves failed
  test exit status and excludes test/benchmark files from the report.
  Do not sum the two percentages or treat a configured artifact as a run
  result or a coverage threshold. Ready Rust tests are not coverage jobs.
- [#550](https://github.com/vllm-project/router/pull/550) requires the MoRIIO
  RDMA smoke to return one nonempty text choice, no error member, and a
  `stop` or `length` finish reason before the smoke-only exit. Even a passing
  response does not establish KV-transfer integrity or model accuracy.

The canonical skill is still absent from main; [PR336](https://github.com/vllm-project/router/pull/336)
remains an open draft. The 13 open personal-skills PRs' file lists did not
overlap these Router paths; #17 touches the shared installer, which is unchanged.
Selection, delivery checkpoints and the two historical defect families (four
correlated outcomes) are unchanged. No new model-accuracy samples, Rust/GPU
execution or CI performance results are claimed.

## Historical bounded refresh, 2026-11-11 Asia/Shanghai

This same-day tip refresh supersedes the midnight main pin below, not the
repository-owned review checklist. The [source manifest](audit-2026-11-11.json)
now records the complete 16-commit, 56-path delta since the November 4 /
v0.1.17 pin, revalidates the eight previously pinned sources (unchanged blobs
at the new tip or PR336 head), and adds seven exact-byte pins for the new
nightly router_policy evidence. This remains a **partial source audit**.

- Personal main baseline: `0fe053ac748f02a670205bea769dc6478498d4fb`.
  [v0.1.17](https://github.com/vllm-project/router/releases/tag/v0.1.17) remains
  the latest published GitHub Release (November 4, 02:25:30 UTC), at
  `3451e66a8ba5416d3e3e8eb3d9ee604211cde042`. Current main is
  [`485e7e24559c111353df9aefabdbbc03f24cd947`](https://github.com/vllm-project/router/commit/485e7e24559c111353df9aefabdbbc03f24cd947)
  (`[Test] add pd merge perf test case (#477)`, 2026-11-11 07:01:31 Asia/Shanghai).
  That commit is one commit and 19 paths after the midnight pin
  `44312e5b52598c28033157f065d7ad352009084c`. The 16 commits after the release
  are **main-only**.
- [#477](https://github.com/vllm-project/router/pull/477) adds a TraceLab
  cold-replay `router_policy` suite under
  [tests/python/e2e/perf/router_policy](https://github.com/vllm-project/router/tree/485e7e24559c111353df9aefabdbbc03f24cd947/tests/python/e2e/perf/router_policy).
  Each case JSON (`cache_aware`, `kv_aware`, `kv_aware_aff`) lists concurrency
  8, 16 and 32; pytest expands those into cells. The cases use four gRPC
  workers, `kv_cache_memory_bytes=12884901888` (12 GiB) per worker,
  `cpu_kv_bytes=0` and `max_model_len=32768`. The `kv_aware_aff` case also sets
  `kv_aware_session_affinity_ttl_secs=1800`. The default case model is
  `Qwen/Qwen3-4B-Instruct-2507`, overridable by `MODEL`.
  [The scenario test](https://github.com/vllm-project/router/blob/485e7e24559c111353df9aefabdbbc03f24cd947/tests/python/e2e/perf/router_policy/test_router_policy_scenarios.py)
  asserts every replay row in `requests.jsonl` has `status=success`; it does
  not fix a request count. These files are not part of the default `ready`
  suite.
- Nightly job `router-policy-perf-e2e` in
  [test-nightly.yml](https://github.com/vllm-project/router/blob/485e7e24559c111353df9aefabdbbc03f24cd947/.buildkite/test-nightly.yml)
  runs only the three c16 cells (`cache_aware/c16 or kv_aware/c16 or
  kv_aware_aff/c16`) on `l4_4` when `ROCM_ONLY != 1` (240-minute timeout, one
  automatic retry). It installs `agentinfer==0.2.0` and uses
  `data/tracelab-ci-uniform-28.jsonl` (documented as 8 sessions, 28 requests)
  unless `TRACELAB_JSONL_URL` replaces that file. The
  [Buildkite README](https://github.com/vllm-project/router/blob/485e7e24559c111353df9aefabdbbc03f24cd947/.buildkite/README.md)
  lists this as L3 "router_policy TraceLab c16 on 4× L4". A configured job,
  case JSON or fixture length is not a successful hardware run, policy-quality
  comparison or measured speedup.
- The eight midnight source pins, including the draft skill, were re-checked
  at the new tip or PR336 head; their Git blobs, SHA-256 and sizes are
  unchanged. The #278 / #200 / #510 / #535 notes in the midnight section still
  apply at this tip.
- The canonical skill remains absent from main; [PR336](https://github.com/vllm-project/router/pull/336)
  is still an open draft at `3fa8e31e8eed24c10ee39cce842dbdeb7a5e8f09`. All 13
  open personal skill PRs and their paginated changed-file lists were
  rechecked, including PR6 (`68d7b38df04c382e9e51c9fde28428181d3bc5a8`) and
  PR17 (`f01a5df38f337e65d80f420e6b22e0b30a5237af`); a second collection page
  was empty. None overlaps these router reference/test paths.
- Daily selection policy, live review checkpoints and historical adjudicated
  cases are unchanged. The label catalog still has `High Priority` and
  `ready`. No open High Priority PRs were found. Ready alone does not
  qualify. No upstream runtime, GPU, performance or hardware validation ran;
  Cargo is unavailable. Uninspected delta paths from earlier post-release
  commits, including EPD/metrics/fallback and most prior CI changes, remain
  pending source coverage. `typos.toml` only excludes the TraceLab fixture
  from typo checks.

## Historical bounded refresh, 2026-11-11 Asia/Shanghai (midnight)

The shared manifest was later updated for the same-day tip `485e7e24`; the
15-commit, 39-path inventory and `44312e5b` links below were accurate at the
midnight pin.

This section supersedes the dated release-status claims below. The
[source manifest](audit-2026-11-11.json) records the complete 15-commit,
39-path delta inventory since the November 4 pin and eight exact-byte source
pins. This is a **partial source audit**, not a completed review of that delta.

- [v0.1.17](https://github.com/vllm-project/router/releases/tag/v0.1.17) is now a published
  GitHub Release (November 4, 02:25:30 UTC), at `3451e66a8ba5416d3e3e8eb3d9ee604211cde042`.
  Previously documented November 4 main behavior belongs to that release;
  do not keep describing all of it as main-only. The following changes at
  [current main](https://github.com/vllm-project/router/commit/44312e5b52598c28033157f065d7ad352009084c) are **after** that release.
- Source-read examples for future targeted checks: [#278](https://github.com/vllm-project/router/pull/278)
  changes lower-bound float checks to reject NaN for cache-aware relative
  balance and retry multiplier. Its regression tests exercise NaN and 1.0.
  Do not infer a new finite-only contract: the unbounded range still accepts
  positive infinity. [Pinned validation source](https://github.com/vllm-project/router/blob/44312e5b52598c28033157f065d7ad352009084c/src/config/validation.rs).
- [#200](https://github.com/vllm-project/router/pull/200) removes early decode-load
  release on an error status. The added `decode_error_body_preserves_other_requests_load`
  test keeps the reservation while an error body is pending, then checks drop/abort
  cleanup without decrementing another request's load. Its streaming, buffered
  and oversized branches are source-read evidence, not locally executed tests.
- [#510](https://github.com/vllm-project/router/pull/510) includes named LoRA in the
  decode binding digest; unsupported adapter identities bypass affinity rather
  than collapsing into the plain binding. Empty/non-string names differ from
  a literal whitespace name. [#535](https://github.com/vllm-project/router/pull/535)
  reuses the selected Program prefill target when the warm protocol declines,
  passing request inputs to the shared picker. For either area, inspect current
  callers and tests rather than extrapolating general backend support.
  [Pinned P/D source](https://github.com/vllm-project/router/blob/44312e5b52598c28033157f065d7ad352009084c/src/routers/http/vllm_pd_router.rs).
- The canonical skill remains absent from main; [PR336](https://github.com/vllm-project/router/pull/336)
  is still an open draft at `3fa8e31e8eed24c10ee39cce842dbdeb7a5e8f09`. Its bytes were revalidated;
  its old `py_test/` examples still need reconciliation with `tests/python/`.
  No repository-owned checklist is copied or replaced here.
- All 13 open personal skill PRs and their paginated changed-file lists were
  checked, including PR6 and PR17; a second collection page was empty. None
  overlaps these router reference/test paths. Existing proposals remain intact.
- Daily selection policy, live review checkpoints and historical adjudicated
  cases are unchanged. The two historical defect families/four correlated
  outcomes are not new accuracy samples. No upstream runtime, GPU, performance
  or hardware validation ran; Cargo is unavailable. Uninspected delta paths,
  including EPD/metrics/fallback/CI changes, remain pending source coverage.

## Historical bounded refresh, 2026-11-04 Asia/Shanghai

This refresh supersedes dated P/D, Completion and CI facts below, not the
repository-owned review checklist. The [source manifest](audit-2026-11-04.json)
pins 38 current-main files and the separate draft skill by Git blob, SHA-256
and byte length. It updates the overnight same-day pin for the version bump
only; architecture/test sources were re-hashed blob-by-blob and unchanged.

- Personal main baseline: `4f3b0644304fa0dd72252dcaf29faaa767d7267c`.
  Router main: [3451e66a8ba5416d3e3e8eb3d9ee604211cde042](https://github.com/vllm-project/router/commit/3451e66a8ba5416d3e3e8eb3d9ee604211cde042).
  Overnight pin was `7b6ff6903c779f8cca51427b34bc68e943936d67`; the complete delta inventory since that pin
  is 1 commit and 4 changed paths (`Cargo.lock`, `Cargo.toml`,
  `py_src/vllm_router/version.py`, `pyproject.toml`) for
  `chore: bump version to 0.1.17 (#495)`. Among pinned sources only
  `Cargo.toml` changed (version `0.1.16`→`0.1.17`; blob
  `257e5c1eb7e159c18d29195dc5d777e2eb3c197d`). Source reading was targeted,
  not a full audit of every line in the fetched files.
- Latest published GitHub Release remains [v0.1.16](https://github.com/vllm-project/router/releases/tag/v0.1.16),
  resolving through its annotated tag to `db02f358da401b60d4ae14eb286163763a0705cc`.
  Lightweight tag [v0.1.17](https://github.com/vllm-project/router/tree/v0.1.17)
  exists at the main tip above, but there is no GitHub Release for v0.1.17
  (API 404). Main is 64 commits ahead of the published v0.1.16 release
  commit; the contracts below remain main-only.
- Main still has no AGENTS.md or canonical review skill. [PR336](https://github.com/vllm-project/router/pull/336)
  remains open/draft at `3fa8e31e8eed24c10ee39cce842dbdeb7a5e8f09`.
  Its unchanged bytes were verified; its older architecture/test map must
  be reconciled with the actual review target.
- All 13 open personal PRs and their complete changed-file lists were checked,
  with an empty second collection page. PR6 and PR17 retain their recorded
  heads (`68d7b38df04c382e9e51c9fde28428181d3bc5a8`,
  `f01a5df38f337e65d80f420e6b22e0b30a5237af`); none overlap these Router-only
  pin refreshes. No proposal or human edit is replaced.
- The label catalog still has `High Priority` (title case) and `ready`. No
  open High Priority PRs were found under that GitHub label spelling. Offline
  selector policy still requires exact lowercase `high priority` (and `ready`
  when the catalog contains `ready`); see `tests/test_router_daily.py`
  `test_exact_label_spelling`. Ready alone does not qualify.

### Current contracts to rediscover

- [KV-aware P/D](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/src/policies/kv_aware.rs)
  now supports HTTP and gRPC, superseding the earlier regular-only restriction.
  Prefill scores reusable KV and work; decode minimizes occupancy with rotating
  ties. Optional P/D session affinity applies to decode only, remains off by
  default and permits fair-share rebinding. [Input preparation and binding](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/src/routers/http/pd_kv_state.rs)
  use per-worker HTTP tokens or actual router-produced gRPC IDs. Unknown
  identities remain routable without cache credit. Placement estimates are
  not physical cache residency or Program admission.
- [Program-scoped HTTP P/D](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/docs/program_scheduling/pd-program-scheduling.md)
  needs configured Program scheduling and request identity; requests without
  a recognized Program identity retain native P/D behavior. Admission uses explicit per-decode-rank
  capacity and affinity; [prefill permits](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/src/routers/http/pd_program_adapter.rs)
  cover the complete prefill body, not the entire decode. Check cancellation
  and body-drop release. A logical seat is not a physical KV lease or
  multi-router ownership guarantee.
- [Warm remote reuse](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/src/routers/http/pd_warm_remote.rs)
  and automatic Acting TTL are separate, default-off extensions. The warm
  path requires the matching `vllm-0.28.0-pd-feedback-v1` engine capability
  contract, token-ID Completions with `return_token_ids`, `n=1` and
  `best_of=1`; streaming needs final usage before publishing a candidate.
  Chat remains on the cold Program path. Check exact-prefix, identity,
  epoch/lease fencing, exclusive claim, complete-response publication and
  load release. On the WarmRemote path, a failed read gets one bounded cold retry;
  ordinary upstream 4xx/429 preserve status/body/headers. The roadmap
  calls LocalAppend later/off, but the implementation and
  [mock tests](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/tests/rust/test_pd_warm_remote.rs)
  contain a calibrated default-off local path; do not claim it is absent.
- [Workflow prediction profiles](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/src/program_scheduling/prediction_profile.rs)
  are shadow-only. Verify bounded online signals and compatible offline seeds;
  terminal completion is no-return while expiry/shutdown are censored.
  Shadow signals do not change admission, pause ordering, TTL or decode-buffer
  fallback. Profile IDs are not metric labels.
- [Rust gRPC P/D](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/src/backend/grpc.rs)
  sends unary one-token Generate to prefill and GenerateStream to decode,
  carrying connector JSON; cached NIXL push identity permits concurrent legs.
  Abort completion fails a leg; client/sibling cancellation sends Control.Abort,
  with a second abort for an unanswered RPC. The
  [documented worker requirement](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/docs/backend/grpc.md#pd-disaggregation)
  is vLLM >=0.30.0 because older connector numeric fields can fail despite a
  successful health probe. A version warning, colocated compatibility or
  mock result does not qualify live P/D or NIXL behavior.
- [Regular HTTP Completion KV routing](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/docs/load_balancing/http_completion_kv.md)
  uses Direct/Worker preparation and preserves validated ingress bytes.
  Explicit IDs need no preparation RPC; text can use worker render/tokenize.
  Retries reuse preparation but select/reserve anew. Unknown modifiers disable
  cache credit while preserving ordinary forwarding; known input tokens still
  count as full cost. No local Completion tokenizer assets or vocabulary validation
  are required. Keep this route distinct from the restricted pure
  `src/backend/completion.rs` library and its tests; those do not establish
  worker alignment or HTTP dispatch.
- [Sticky least-loaded](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/src/policies/sticky_least_loaded.rs)
  counts active sessions, not in-flight requests or KV occupancy. New sessions
  use healthy least-session-count workers with rendezvous tie breaking;
  assignments persist until inactivity expiry, finish or unavailable-worker
  reassignment. Stateless requests are balanced without recording a session.
  Do not conflate this policy with KV-aware soft affinity or Program seats.

### CI and evidence boundaries

[Buildkite](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/.buildkite/pipeline.yml)
now uploads separate `test-ready.yml`, `test-merge.yml` and `test-nightly.yml`
pipelines. Follow both uploader and per-job gates, not the earlier blanket
trusted-PR XGMI rule: ready selects non-default branches with that label;
merge selects ordinary main, its merge queue or `merge-test`; nightly selects
main with `NIGHTLY=1` or non-default `nightly-test`. The merge lane has bounded
MoRI XGMI/RDMA smoke; full matrices and gRPC/L1 performance are nightly.
The ready lane adds KV-aware functional and gRPC P/D smoke coverage.
Configured jobs, mocks and rendered YAML are not successful hardware runs.

CPU Rust commands remain `cargo test --features cpu,ready --lib --bins` and
`cargo test --features cpu,ready --test '*'`. Python CPU selection is
`pytest tests/python/ -v --ignore=tests/python/e2e -m "ready and cpu"`;
the gRPC P/D integration wrapper has four-L4 hardware marks and is excluded.
Current Cargo vLLM frontend dependencies and NVIDIA images pin 0.30.0.
Check nonzero test counts and prerequisites at the target.

The [L1 performance checker](https://github.com/vllm-project/router/blob/3451e66a8ba5416d3e3e8eb3d9ee604211cde042/tests/python/e2e/perf/l1_encode/check.py)
checks encoding/reuse metrics, reuse bands and enabled/bypass state. It does
not compare encoding speed across on/off scenarios; GPU TTFT/end-to-end time
is not an isolated encoding-speed measurement. Do not turn its assertions
or documentation's expected reductions into measured speedup claims.

### Maintenance validation and limits

The selector policy is unchanged. Network-free coverage retains pagination,
unknown/API-error snapshots, exact labels, old PR/new head, stale refetch,
cross-policy coverage and the ten-distinct-PR daily cap. No live review queue
or delivery checkpoint was advanced.

The two historical defect/fix families still provide four correlated outcomes;
all eight pinned historical source records remain the prior revalidated set.
This is not a new reviewer-accuracy sample. The full personal-repository suite
passes 266 tests, including 41 Router tests and the updated November audit pin
assertions. Frontmatter, source pins, local links, routing/manifests,
temporary-folder installs, Python/JSON/shell parsing and diff whitespace pass.

Cargo/rustc are unavailable. No upstream Rust/Python test suite, live serving,
model/tokenizer parity, GPU/ROCm/RDMA/NIXL, performance or distributed-cleanup
test ran. The large `vllm_pd_router.rs` caller was not inspected; current-main
source coverage remains partial. Suitable next checks in a capable isolated
environment include `cargo test --features cpu,ready --test grpc_pd_routing`,
`--test test_pd_program_scheduling`, `--test test_pd_warm_remote` and
`--test completion_preparation`, plus affected policy/library tests.
These are proposed commands, not reported passes.

## Historical bounded refresh, 2026-10-28 Asia/Shanghai

This refresh supersedes dated reachability, reservation and test-command facts
below, not the canonical repository-owned review checklist. The
[source manifest](audit-2026-10-28.json) pins 23 current-main files and the
separate draft skill by Git blob, SHA-256 and byte length.

- Personal main baseline: `0185aac674208a993a0c5d003c16f33792c4cefe`.
  Router main: [a774cdda09237da16e33e67f725998ff4db920a3](https://github.com/vllm-project/router/commit/a774cdda09237da16e33e67f725998ff4db920a3).
  The complete delta inventory since the prior audit pin is 19 commits and 262
  changed paths; the same-day tip moved one commit after the morning pin
  (`9e58176e`), touching only `docs/cli_reference.md` and
  `scripts/check_cli_reference.py`. Source inspection is targeted, not a
  semantic audit of every changed line.
- Latest published release remains [v0.1.16](https://github.com/vllm-project/router/releases/tag/v0.1.16)
  at `db02f358da401b60d4ae14eb286163763a0705cc`; main is 40 commits ahead.
  The contracts below are main-only, not a released-artifact qualification.
- Main still has no AGENTS.md or canonical review skill. PR336 remains
  open/draft at `3fa8e31e8eed24c10ee39cce842dbdeb7a5e8f09`; use that explicit
  source and revalidate its dated architecture/test map against the target.
- All 13 open personal PRs were enumerated, followed by an empty page. PR6
  and PR17 retain their previously recorded heads
  (`68d7b38df04c382e9e51c9fde28428181d3bc5a8`,
  `f01a5df38f337e65d80f420e6b22e0b30a5237af`); their complete file lists do not
  overlap these Router-only files. No proposal or human edit is replaced.
- The High Priority label catalog entry exists, but no open High Priority PRs
  were present for coverage inspection (ready alone does not qualify).

### Current contracts to rediscover

- [KV-aware selection](https://github.com/vllm-project/router/blob/a774cdda09237da16e33e67f725998ff4db920a3/src/policies/kv_aware.rs)
  now selects and reserves atomically: the receipt already owns worker-load and
  request-slot reservations, plus any affinity reference. The HTTP
  [RequestLoadGuard::from_selection](https://github.com/vllm-project/router/blob/a774cdda09237da16e33e67f725998ff4db920a3/src/routers/http/router.rs)
  adopts that reservation rather than incrementing again. The earlier blanket
  “selection alone must not reserve” advice no longer applies to this API.
  Check dispatch failure, retries, cancellation and body drop for exactly-once
  release. Optional affinity is off by default, and a preparation hint must be
  revalidated at selection; retry exclusions do not themselves invalidate a
  still-valid binding. HTTP paths can now render/tokenize for KV placement,
  superseding the earlier universal HTTP load-only description. A placement
  score is still not proof of an actual backend cache hit.
- [CLI reference](https://github.com/vllm-project/router/blob/a774cdda09237da16e33e67f725998ff4db920a3/docs/cli_reference.md)
  now documents static KV-event source flags (`--kv-event-source`,
  `--kv-event-replay-source`, `--kv-event-block-size`, `--kv-event-model`) and
  `--kv-aware-session-affinity-ttl-secs`, with the documented
  `--max-tree-size` default aligned to `1 << 25` / `33554432`. The companion
  [check_cli_reference.py](https://github.com/vllm-project/router/blob/a774cdda09237da16e33e67f725998ff4db920a3/scripts/check_cli_reference.py)
  treats `Option<…>` scalar fields as their inner types with an `unset` default
  marker. Docs/check agreement is not live KV-event or affinity evidence.
- [L1 encoding cache](https://github.com/vllm-project/router/blob/a774cdda09237da16e33e67f725998ff4db920a3/src/backend/l1_encode_cache/mod.rs)
  stores router-side prefix token IDs, not worker KV. It is off by default
  (`VLLM_ROUTER_L1_CACHE`), after the exact L0 lookup and before full encoding.
  Prefix reuse requires validated added-token boundaries; the scope is text
  gRPC, not HTTP workers or multimodal placeholders. Follow tokenizer namespace,
  salt, fallback and optional verification-mismatch disablement together.
  Estimated retained heap is not RSS, and fixture parity is not live-model or
  performance evidence.
- The [gRPC adapter](https://github.com/vllm-project/router/blob/a774cdda09237da16e33e67f725998ff4db920a3/src/backend/grpc.rs)
  now reaches `/v1/completions` token-ID dispatch. Distinguish it from
  [completion preparation](https://github.com/vllm-project/router/blob/a774cdda09237da16e33e67f725998ff4db920a3/src/backend/completion.rs),
  a pure preparation layer that does not automatically rewrite or dispatch HTTP
  requests. Follow supported fields, tokenizer frontend and response conversion
  together; do not infer live serving parity from preparation tests alone.
- [Current Cargo test inventory](https://github.com/vllm-project/router/blob/a774cdda09237da16e33e67f725998ff4db920a3/Cargo.toml)
  relocates integration tests to `tests/rust/`; Rust tests are gated by `cpu`
  and `ready`. Current CI uses `cargo test --features cpu,ready --lib --bins`
  and `cargo test --features cpu,ready --test '*'`. Bare historical commands
  may execute no gated tests. Python tests are under `tests/python/`, with
  the `ready and cpu` marker selection. Inspect actual test counts and
  prerequisites rather than accepting a zero-test success as coverage.
- [Buildkite XGMI](https://github.com/vllm-project/router/blob/a774cdda09237da16e33e67f725998ff4db920a3/.buildkite/pipeline.yml)
  is restored for default-branch non-PR builds, merge queue and same-repository
  PRs, plus trusted UI/API `RUN_ROCM_XGMI=1`; fork PRs remain excluded from that
  automatic PR condition. RDMA is still a separate nightly/manual lane.
  Configured eligibility is not a successful run or GPU correctness evidence.

### Maintenance validation and limits

The Router selector still validates owner/name delivery identities and normalizes
repository casing before deduplication and daily accounting. Three baseline
failure assertions demonstrate that casing previously lost same-head coverage
and the ten-distinct-PR cap, and malformed history was treated as another repo.
The cap, exact-label policy, source ownership and delivery authority are unchanged.

The existing two historical defect/fix families retain four correlated outcomes;
eight historical source records were previously matched for full hashes and
excerpts. No new reviewer-accuracy sample is claimed. The network-free suite
passes 259 tests, including Router selection/corpus/packaging tests, with
frontmatter, source pins, local links, manifests/routing, temporary-folder
installation, Python/JSON/shell parsing and whitespace checks. Fixtures validate
normalized collector snapshots, not live pagination, ancestry or concurrency.

Cargo/rustc are unavailable here. No upstream Rust/Python suites, native serving,
tokenizer/model parity, GPU/ROCm/RDMA, performance or distributed cleanup ran.
No live review or delivery checkpoint was advanced, no upstream code changed,
and no other project's selection policy was edited.

## Historical freshness update, inspected 2026-10-21 Asia/Shanghai

This bounded refresh supersedes the dated main-only reachability and CI facts
below, not the repository-owned review checklist. [Source identities](audit-2026-10-21.json)
pin 19 current implementation, documentation and test files by commit, Git blob,
SHA-256 and byte length. Byte verification is not full semantic coverage.

- Personal main inspected: `d741ca228e29d01f9b4a61e68e69b4ab43ad5e9e`.
  Router main: [5a840370e054dc3c4615be2d5a7a9e6a304ca354](https://github.com/vllm-project/router/commit/5a840370e054dc3c4615be2d5a7a9e6a304ca354),
  11 commits after the October 14 pin. The complete commit and changed-file
  inventories were enumerated; this is not a full audit of every changed line.
- The latest published release remains [v0.1.16](https://github.com/vllm-project/router/releases/tag/v0.1.16),
  at `db02f358da401b60d4ae14eb286163763a0705cc`; main is 21 commits ahead.
  The changes below are main-only, not additions to that released artifact.
- Main still has no AGENTS.md or canonical review skill. PR336 remains
  open/draft at `3fa8e31e8eed24c10ee39cce842dbdeb7a5e8f09`; its skill bytes
  match the Git blob and SHA-256 recorded below. Its architecture snapshot
  predates the new policy; resolve implementation at the actual review target.
- All 13 open personal PRs were enumerated. PR6 and PR17 retain the heads
  recorded below; their complete four-file and 19-file inventories do not
  overlap this Router supplement or its tests. No PR, human edit, shared
  installer, manifest or other project's review policy is replaced.

### Main-only contracts to revalidate

- [KV-aware selection](https://github.com/vllm-project/router/blob/5a840370e054dc3c4615be2d5a7a9e6a304ca354/src/policies/kv_aware.rs)
  is now reachable through the regular/co-located router, superseding the
  earlier index-only state. Effective P/D policies reject `kv_aware`.
  The gRPC chat path supplies prepared token IDs; HTTP falls back to load-only
  scoring, not observed KV reuse. Discovery failure likewise loses placement
  credit rather than proving an empty backend cache. Follow cache identity,
  worker/rank binding and per-request LoRA hashing; nonempty cache salt disables
  placement credit because event identity cannot establish that namespace.
- The scorer includes remaining prefill work plus active prefill work, times
  the projected request count (the maximum observed count plus this request).
  Device reuse starts at a contiguous prefix; transfer credit uses a compatible
  continuation, not a sum of overlapping tiers or disconnected tails. Preserve
  last-token logits work and round fractional remaining work up. Temperature
  zero minimizes cost; positive temperature samples. These are source
  contracts, not latency, throughput or cache-hit measurements.
- [Request accounting](https://github.com/vllm-project/router/blob/5a840370e054dc3c4615be2d5a7a9e6a304ca354/src/routers/http/router.rs)
  uses selection receipts and shared guards across dispatch, response
  consumption, cancellation and body drop. Selection alone must not reserve a
  slot. gRPC's first model output, rather than any SSE role frame, transitions
  prefill accounting; HTTP uses its first body frame. Check retry/failure,
  buffering, stream completion and disconnect paths for exactly-once release.
- [Strict structural decoding](https://github.com/vllm-project/router/blob/5a840370e054dc3c4615be2d5a7a9e6a304ca354/src/kv_index/decode.rs)
  rejects malformed MessagePack, trailing bytes, invalid UTF-8, duplicate or
  unknown fields and unsupported events atomically. Its payload, depth and
  event-count limits do not establish a hard decoded-heap budget. The live
  subscriber uses this shared decoder and remains multi-tier/ownership aware.
  Do not conflate it with [separate device admission](https://github.com/vllm-project/router/blob/5a840370e054dc3c4615be2d5a7a9e6a304ca354/src/kv_index/admit.rs):
  the narrow GPU/group-0/local, complete-block, 32-byte-hash checks preserve
  batch rank and do not establish publisher identity, freshness or independently
  addressable/native-DP routing. Shape acceptance is not routing eligibility.
- [Endpoint validation](https://github.com/vllm-project/router/blob/5a840370e054dc3c4615be2d5a7a9e6a304ca354/src/kv_index/endpoints.rs)
  rejects duplicate/shared publishers and unspecified connect hosts, including
  IPv4-mapped IPv6 aliases. It retains exact registry ownership strings;
  syntactic canonicalization is not DNS resolution or publisher authentication.
- Other landed fixes need target-specific regression checks: PR360 forces
  prefill `min_tokens=1` as well as `max_tokens=1`; PR319 excludes unhealthy
  workers from cache-aware imbalance statistics; PR232 skips unhealthy workers
  for proxy GET endpoints. PR281 adds token-bucket-derived, upward-rounded,
  minimum-one-second `Retry-After` hints to queue-full and no-queue/no-token
  429 paths, not every error response. A hint is not
  a reservation or a guarantee that a retry will be admitted.
- [The MoRI XGMI lane](https://github.com/vllm-project/router/blob/5a840370e054dc3c4615be2d5a7a9e6a304ca354/.buildkite/pipeline.yml)
  is temporarily disabled for automatic builds while the MI300X host-image
  issue is unresolved; trusted manual UI/API runs with `RUN_ROCM_XGMI=1`
  remain configured. A missing automatic lane is not passing ROCm evidence.

### Validation and limits

The two historical defect/fix families and four correlated outcomes remain
unchanged. Eight historical source records were re-fetched and matched full
Git blob/SHA-256 and excerpt pins. No new accuracy sample is claimed.
The label/new-head policy, ten-distinct-PR daily cap and delivery deduplication
are unchanged; no live review queue or delivery checkpoint was advanced.

The personal-repository suite passed 251 network-free tests, including the
Router selector, corpus grounding/severity, source manifests and temporary-folder
installation checks. Frontmatter, affected links, JSON/Python parsing, routing,
shell syntax and diff whitespace passed. These tests exercise normalized
collector snapshots, not live API pagination or ancestry verification.

Cargo and rustc are unavailable. No upstream Rust/Python suites, live serving,
model/tokenizer parity, GPU/ROCm/RDMA, performance or distributed cleanup ran.
Suggested focused checks in a capable isolated environment are
`cargo test --lib policies::kv_aware`, `cargo test --lib kv_index::decode`,
`cargo test --test kv_device_consumer`, `cargo test --test kv_endpoint_worker_hosts`,
and the relevant HTTP-router, prefill, cache-aware and rate-limit regression
tests. These commands are suggestions, not reported passes. The canonical
draft contains no linked helper/reference bundle to execute.

## Historical freshness update, inspected 2026-10-14 Asia/Shanghai

This bounded update supersedes the historical release and L0 reachability
statements below; it does not replace the repository-owned checklist.

- Personal main inspected: `836a88e8e75d02292e996b817116d1b5f4c0a6ad`.
  Router main inspected: [442b8bb74fba09052428cf3af0513916a4f92b43](https://github.com/vllm-project/router/commit/442b8bb74fba09052428cf3af0513916a4f92b43),
  20 commits after the previous `10340964` snapshot. Commit metadata and the
  complete changed-file inventory were checked; this is not a full audit of
  those 20 commits. Main has no AGENTS.md or canonical review skill yet.
- [PR336](https://github.com/vllm-project/router/pull/336) remains open/draft at
  `3fa8e31e8eed24c10ee39cce842dbdeb7a5e8f09`; its actual skill bytes retain the
  Git blob and SHA-256 recorded below. It predates these 20 main commits.
  Read current implementation and this dated delta rather than treating that
  draft's architecture map as a complete description of current main.
- [v0.1.16](https://github.com/vllm-project/router/releases/tag/v0.1.16) was
  published on 2026-10-09 at 07:14 UTC, resolving through its annotated tag to
  `db02f358da401b60d4ae14eb286163763a0705cc`. Main is ten commits ahead.
  The release includes the initial multi-tier KV index and the L0 library,
  but not the subsequent gRPC L0 integration, EPD prototype, or KV segment
  contract below. Release notes describe Docker `v0.1.16.1` as a smoke-test
  CI correction with unchanged router code; registry artifacts were not tested.
- Open personal PR6 and PR17 retain the heads recorded below. Their full
  changed-file lists do not touch this supplement. The other open personal PRs
  were enumerated; no Router-specific competing skill update was identified.
  No shared routing, installer, human edits or open PRs were changed.

### Main-only contract deltas

- [gRPC L0 integration](https://github.com/vllm-project/router/blob/442b8bb74fba09052428cf3af0513916a4f92b43/src/backend/encode_cache.rs)
  is now reachable through `EngineFrontend`, model loading and chat encoding
  ([PR340](https://github.com/vllm-project/router/pull/340)). It remains off by
  default; `VLLM_ROUTER_L0_CACHE` enables it. Distinguish the per-model loaded
  frontend cache from the shared encoding cache. Exact keys include tokenizer
  instance, rendered text, special-token option and cache salt. Token IDs bypass
  encoding; unknown or stochastic tokenizer configurations bypass caching.
  Only successful encodings are retained. Rendering/validation still occur for
  each request, retries reuse prepared requests, and estimated bytes are not RSS.
  Review source and [fixture-backed parity tests](https://github.com/vllm-project/router/blob/442b8bb74fba09052428cf3af0513916a4f92b43/tests/grpc_frontend_l0.rs)
  together; they are not live-model performance or production qualification.
- [Experimental EPD](https://github.com/vllm-project/router/blob/442b8bb74fba09052428cf3af0513916a4f92b43/docs/epd.md)
  adds native Rust CLI JSON-metadata orchestration for static HTTP E+PD or E/P/D,
  DP=1, without IGW or Python-launcher configuration. Embeddings move through
  engine EC connectors; the router handles metadata and transfer handles, not
  tensors. Verify selected P/PD destination, media order, independent transfer
  IDs for repeated media, raw-media fallback and EC cleanup. Encoder failures
  must not forward partially prepared requests. There is no automatic EPD
  replay; abandoned Mooncake pushes use best-effort cancellation, with backend
  expiry as fallback. After successful consumer response headers, completion
  cleanup belongs to the consumer. Image evidence does not prove audio/video
  coverage. See [implementation and regression source](https://github.com/vllm-project/router/blob/442b8bb74fba09052428cf3af0513916a4f92b43/src/routers/http/epd.rs).
- KV indexing landed in the release, but main subsequently fixes partial-edge
  traversal ([PR366](https://github.com/vllm-project/router/pull/366)) and shared
  path hash aliases ([PR357](https://github.com/vllm-project/router/pull/357)).
  [PR370](https://github.com/vllm-project/router/pull/370) replaces scalar tier
  depth with maximal half-open held-block segments, retaining tails after gaps.
  Read the [current match type and aggregation](https://github.com/vllm-project/router/blob/442b8bb74fba09052428cf3af0513916a4f92b43/src/kv_index/indexer.rs#L22-L38),
  owner identity, holes and prefix-contiguity tests before policy/cost reasoning.
  An index/API change does not establish an enabled end-to-end KV-aware policy.
- Current [contribution instructions](https://github.com/vllm-project/router/blob/442b8bb74fba09052428cf3af0513916a4f92b43/CONTRIBUTING.md)
  require human contributor intent and evidence before contributor implementation
  or PR submission. They explicitly do not alter independent-review eligibility;
  retain the configured daily label/new-head policy below.

### Validation and limits of this update

The two historical defect families/four bounded outcomes below are retained;
no new accuracy sample or runtime verdict is claimed. Existing offline selector,
corpus, grounding, severity, routing and installation checks remain applicable.
The canonical skill has no linked reference bundle or executable helper to run.
Cargo/rustc are unavailable here, so Rust suites, live serving, tokenizer/model
parity, GPU/ROCm/RDMA, EPD backend cleanup and performance were not executed.
Focused commands for a capable isolated environment include:

- `cargo test --test grpc_frontend_l0`
- `cargo test --lib backend::encode_cache`
- `cargo test --lib routers::http::epd::tests`
- `cargo test --test test_pd_routing test_epd_handoff`
- `cargo test --test kv_index_prefix_contiguity`
- `cargo test --test kv_index_sequence_lifecycle`

These are suggested checks, not reported passes. Re-resolve source revisions on the next
review; this update does not advance a live PR-review or delivery checkpoint.

The personal-repository unittest suite passed 224 network-free tests. All 22
skill entrypoints passed frontmatter checks; scoped local links, JSON manifests,
Python parsing, shell syntax and diff whitespace passed. The suite exercises
Router installation/routing for Codex, Claude and Cursor in temporary folders,
including repeat installs and preservation of human edits. Eight historical
source records were re-fetched and matched their full Git blob/SHA-256 and
excerpt pins. The canonical draft bytes matched their recorded identities.
An independent source-inspection pass checked release/main separation, L0
reachability and KV-index evolution; neither pass executed upstream Rust.

## Selection contract

For the explicitly configured daily brief, follow the [shared personal label/new-head contract](../../../daily-label-queue.md)
with repository `vllm-project/router`. Validate delivered repository identities
as owner/name and compare them case-insensitively; malformed identities are
unknown, not evidence of a different repository.

Serialize concurrent selection and delivery or reconcile reservations against
the same ledger; the adapter does not enforce a cross-process cap. See
`tests/test_router_daily.py` for executable normalized snapshots.

## Historical sources and overlap, inspected 2026-10-07 Asia/Shanghai

- Personal main baseline: `563a25235f295eb10f52783ff7eadb4aa32cccef`
- Router main: [10340964bd8c64a25fcd36458c43edf924dfe2e0](https://github.com/vllm-project/router/commit/10340964bd8c64a25fcd36458c43edf924dfe2e0)
- The releases API returned an empty collection. The latest version tag is
  [v0.1.15](https://github.com/vllm-project/router/tree/v0.1.15), resolving to
  `1fbcde7443d75b36befb61bc081f64c2a1f13a4b`; main is 42 commits ahead.
  A version tag is not evidence of a published GitHub release or runtime validation
- The canonical skill is still proposed in [PR336](https://github.com/vllm-project/router/pull/336),
  open and draft at `3fa8e31e8eed24c10ee39cce842dbdeb7a5e8f09`.
  Its sole parent is the current main pin above, so there are no newer main
  changes since its architecture snapshot. Main does not contain the skill.
  Load this explicit draft revision until merged; never attribute it to main.
  SKILL Git blob: `75e7b940c1eb0eabddc588259b659a87117cd340`;
  exact-byte SHA-256: `ca3b87f02ff52c6548aeca0c7e6f3d1082a12a4670bb8e271c5f3f531ceb7b0f`
- There was no prior complete Router audit ledger in this personal skill.
  This starts a bounded source record, not a claim that all 42 commits or the
  runtime have been audited. The repository-owned skill remains canonical
- [PR6](https://github.com/hsliuustc0106/hsliuustc0106-skills/pull/6)
  at `68d7b38df04c382e9e51c9fde28428181d3bc5a8` and
  [PR17](https://github.com/hsliuustc0106/hsliuustc0106-skills/pull/17)
  at `f01a5df38f337e65d80f420e6b22e0b30a5237af` remain open.
  Their changed-file lists concern Omni review/maintenance and shared discovery.
  This Router-only supplement leaves those files, human edits and PRs untouched

## Historical bounded observations (2026-10-07)

Read actual target metadata, instructions, callers and fixtures before applying
these dated observations. The canonical draft already covers the landed NIXL
push-mode PR187, gRPC PR283, Progress-TTL scheduling PR286, WASM PR251, and CI
split PR282. Do not port Omni model/stage or AFD attention/FFN contracts here.

- [gRPC contract](https://github.com/vllm-project/router/blob/10340964bd8c64a25fcd36458c43edf924dfe2e0/docs/backend/grpc.md)
  distinguishes HTTP transparent proxying from tokenized gRPC requests. The
  current gRPC path explicitly rejects active tool calling, reasoning_effort,
  and multimodal input. Missing parity with these rejected capabilities is not
  automatically an introduced defect. Model cache keys and wire model identity
  are separate; trace the actual frontend lowering and dependency pins
- [Program scheduling](https://github.com/vllm-project/router/blob/10340964bd8c64a25fcd36458c43edf924dfe2e0/docs/program_scheduling.md)
  is enabled explicitly and has per-request opt-in. Default canonical metadata
  and optional `auto` identity inputs differ. Do not demand queue/admission
  behavior for requests that intentionally stay on the native path
- [Tokenizer L0 cache](https://github.com/vllm-project/router/blob/10340964bd8c64a25fcd36458c43edf924dfe2e0/src/tokenizer/cache.rs#L1-L70)
  is an opt-in library wrapper with deterministic/fixed-setting requirements;
  its estimated retained bytes are not process RSS. No production callsite was
  found for that wrapper or the exported `StopSequenceDecoder` in the pinned
  tree. Neither is the per-model cache in `src/backend/preprocess.rs`.
  The gRPC frontend uses external `vllm_tokenizer::IncrementalDecoder`, so the
  historical stop-decoder case below does not establish a gRPC service outage
- [PR271](https://github.com/vllm-project/router/pull/271) preserves repeated
  allowed response headers with append rather than replacement. Its fixed
  case covers repeated Set-Cookie and the existing name filter, not all proxy
  semantics or dynamic Connection-nominated headers
- [PR272](https://github.com/vllm-project/router/pull/272) fixes arbitrary-byte
  UTF-8 suffix slicing in the exported tokenizer library. Follow hidden and
  visible stops, byte-length jail accounting, mismatch release and ASCII
  behavior. Do not infer production reachability merely from a public export
- [Current Buildkite gates](https://github.com/vllm-project/router/blob/10340964bd8c64a25fcd36458c43edf924dfe2e0/.buildkite/pipeline.yml)
  use Rust 1.95.0/bookworm with OpenSSL/pkg-config/protobuf prerequisites;
  WASM unit tests need the example component. Focused pair replay commands are
  `cargo test --lib routers::header_utils::tests` and
  `cargo test --lib tokenizer::stop::tests` (not run in this pass).
  [grpc_vs_http_e2e](https://github.com/vllm-project/router/blob/10340964bd8c64a25fcd36458c43edf924dfe2e0/tests/grpc_vs_http_e2e.rs#L1-L12)
  uses in-process mocks and fake IDs; its name does not establish live model,
  GPU or tokenizer parity. Python CI builds/installs the package first;
  GPU P/D, ROCm MoRI and RDMA lanes remain distinct hardware evidence

## Corpus and limits

[Adjudicated cases](adjudicated-cases.json) contain two purposively selected
historical defect/fix pairs, four outcomes total. Public merged fixes, regression
source, pinned callers and independent source inspection support the labels.
Severity is this corpus's bounded adjudication, not a quoted upstream rating.
Fixed-clean means only that the named defect is absent; neither merged PR is a
current introduced blocker, whole-runtime approval or readiness verdict.

Network-free tests validate exact excerpt hashes, source/routing/severity
contracts and supplementary Python mechanism models tied to the pinned Rust
operations. They do not compile or execute Rust and are not reviewer accuracy,
precision, recall, a blinded evaluation, or four independent samples. Exact full
historical file hashes and excerpt bytes were checked against the Git objects.

This is a partial public-source audit. Cargo and rustc were unavailable; no
upstream Rust/Python suites, live HTTP/gRPC, model inference, GPU/ROCm/RDMA,
performance, scheduler stress or distributed teardown were run. No live daily
queue or delivery ledger was changed. The adapter trusts verified collector
flags; it does not fetch pages, prove ancestry, serialize deliveries or establish
remote freshness. Unknown API results remain blockers, never successful empties.

Validation for this pass: 30 network-free selector tests, five corpus
source/severity/routing/mechanism checks and one Router packaging test passed;
the full personal-repository suite passed 149 tests. An independent 20-test
selector pass included 2,000 seeded randomized snapshots. All 20 skill
entrypoints passed frontmatter validation; scoped local links, JSON manifests,
installation routing for all three supported tools, shell syntax, Python parsing
and diff whitespace were checked. Eight historical source records matched full
Git blob/SHA-256 and excerpt pins. The canonical draft contains no executable
helpers. These checks validate the bounded supplement, not upstream behavior.
