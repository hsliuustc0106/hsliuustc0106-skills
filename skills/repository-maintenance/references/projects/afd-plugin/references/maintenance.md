# Personal daily selection and bounded AFD audit

The repository-owned review skill remains canonical. This supplement covers the
explicitly configured personal daily queue and dated source-inspection results;
it does not authorize upstream reviews, labels, merges, or code changes.

## Selection contract

For the explicitly configured daily brief, follow the [shared personal label/new-head contract](../../../daily-label-queue.md)
with repository `vllm-project/afd-plugin`. Normalize valid GitHub
owner/repository identities case-insensitively before consulting history;
malformed identities make the checkpoint unknown.

Serialize concurrent selection and delivery or reconcile reservations against
the same ledger; the adapter does not enforce a cross-process cap. See
`tests/test_afd_daily.py` for executable normalized snapshots.

## Current bounded refresh, 2026-12-30 Asia/Shanghai

Main [`b5454a3a`](https://github.com/vllm-project/afd-plugin/commit/b5454a3a36349a5e0b781eea2f7fc7fd1e6cff93)
is [three commits / 11 changed paths](https://github.com/vllm-project/afd-plugin/compare/72bab6bfeed841797b4f341d6cce82e29926e392...b5454a3a36349a5e0b781eea2f7fc7fd1e6cff93)
beyond the prior audit. The latest published prerelease remains v0.34.0rc1;
this is a main-only evidence refresh.

- **A5 synchronous MXFP8 is deferred, not green.** [#803](https://github.com/vllm-project/afd-plugin/pull/803)
  removes the 950DT V4-Flash 4A4F MXFP8 case from pytest and both CLI lists;
  [#802](https://github.com/vllm-project/afd-plugin/issues/802) records the
  restoration criteria. The bundled
  [A2E binding](https://github.com/vllm-project/afd-plugin/blob/b5454a3a36349a5e0b781eea2f7fc7fd1e6cff93/csrc/npu/pybind/torch_binding.cpp#L136-L140)
  exposes 12 arguments and returns five tensors, while the
  [mode-4 capability probe](https://github.com/vllm-project/afd-plugin/blob/b5454a3a36349a5e0b781eea2f7fc7fd1e6cff93/afd_plugin/compat/npu/ops.py#L94-L148)
  requires 14 arguments including positional `x_scale` and `quant_mode`;
  a matching input schema alone does not prove the sixth scale output.
  Require a bundled-build run restoring the original case ID, activation,
  scale and routing checks, BF16 compatibility, ten exact answers, graph
  evidence on all eight ranks and cleanup. Historical out-of-tree operator
  runs do not qualify the shipped build.
- **Distinguish liveness, correctness and graph evidence.** The
  [E2E contract](https://github.com/vllm-project/afd-plugin/blob/b5454a3a36349a5e0b781eea2f7fc7fd1e6cff93/docs/design/module/e2e_testing.md#L354-L391)
  keeps V4-Flash BF16 2A2F/8A8F as completion-only smoke. The V4.1 4A4F
  manual watch now uses 512 MiB HCCL buffers on both roles ([#798](https://github.com/vllm-project/afd-plugin/pull/798));
  three rounds of four nonempty responses and cleanup establish neither
  accuracy nor graph replay. [#796](https://github.com/vllm-project/afd-plugin/pull/796)
  clarifies the format for 65 Mega decode requests without relaxing the
  eight-identical-integer and stop checks; the host fixture rejects an
  extra equation. Do not treat a prompt or buffer adjustment as a model
  accuracy or device-qualification improvement. Check actual artifacts,
  selected cases, skipped coverage and paired hardware configuration.

Both exact labels still exist; none of the 20 open PRs carries both.
Selection and the two historical adjudicated defect/fix pairs are unchanged.
No upstream execution, accelerator run, or review-accuracy claim.

## Historical bounded refresh, 2026-12-29 Asia/Shanghai

Main [`72bab6bf`](https://github.com/vllm-project/afd-plugin/commit/72bab6bfeed841797b4f341d6cce82e29926e392)
is [12 commits / 257 changed paths](https://github.com/vllm-project/afd-plugin/compare/e2f04f4313366e6955fe4add1b39d3ab87338397...72bab6bfeed841797b4f341d6cce82e29926e392)
after the previous audit and 56 commits beyond the latest published
[v0.34.0rc1 prerelease](https://github.com/vllm-project/afd-plugin/releases/tag/v0.34.0rc1).
The following is a bounded main-only audit, not a review of all 257 paths.

- **0.36 upgrade: validate the pin, ordinary serving and both role lifecycles.**
  [#790](https://github.com/vllm-project/afd-plugin/pull/790) integrates CUDA,
  Ascend and the [engine lifecycle patch refactor #787](https://github.com/vllm-project/afd-plugin/pull/787).
  The [runtime gate](https://github.com/vllm-project/afd-plugin/blob/72bab6bfeed841797b4f341d6cce82e29926e392/afd_plugin/compat/vllm.py),
  [runtime extra](https://github.com/vllm-project/afd-plugin/blob/72bab6bfeed841797b4f341d6cce82e29926e392/pyproject.toml)
  and [CUDA CI image](https://github.com/vllm-project/afd-plugin/blob/72bab6bfeed841797b4f341d6cce82e29926e392/docker/Dockerfile.ci)
  now target 0.36.0. The [installation record](https://github.com/vllm-project/afd-plugin/blob/72bab6bfeed841797b4f341d6cce82e29926e392/docs/installation.md#ascend-npu-installation)
  pins vLLM `770a0d5e`, vLLM-Ascend `86f638ed` and the immutable A5 image
  digest; a moving nightly tag or Ascend distribution version alone is not
  equivalent. Compare copied engine functions against the exact upstream
  sources, including the AFD-off and overlapping-launch paths, and check
  async Attention coordinator selection, FFN shutdown, documented wrapper
  exceptions and same-PR pin coherence. The
  [support record](https://github.com/vllm-project/afd-plugin/blob/72bab6bfeed841797b4f341d6cce82e29926e392/docs/support.md)
  reports 21 single-host H20 E2E cases and 12 single-host 950DT cases passed
  at earlier integration revisions, not an independent current-main run.
  All 21 CUDA cases shut down gracefully; only the three Mega NPU cases
  did so, and the other nine logged internal forced termination. Do not
  infer full accuracy, throughput, whole-fabric isolation or clean NPU
  teardown from 33/33 functional passes.
- **DeepEP M2N NCCL is a distinct functional fallback and now has a PR gate.**
  [#754](https://github.com/vllm-project/afd-plugin/pull/754) adds
  `transport: nccl` on SM80+, while `afdep` remains the default and
  `afdep`/`nixl_afd` require SM90+. The
  [transport contract](https://github.com/vllm-project/afd-plugin/blob/72bab6bfeed841797b4f341d6cce82e29926e392/docs/design/module/connector_contracts.md)
  permits flat role placement with NCCL. The
  [implementation](https://github.com/vllm-project/afd-plugin/blob/72bab6bfeed841797b4f341d6cce82e29926e392/afd_plugin/connectors/gpu/deepep_m2n/nccl.py#L3-L43)
  delivers dense token-major rows to every FFN rank; check eager exact
  per-rank counts versus fixed capture buckets, independent DBO lane
  communicators, grouped transfers on the lane stream, partial-sum combine,
  and collective PyNCCL/allocator preflight before communicator creation.
  It is not an optimized per-expert transport or a performance claim.
  [#782](https://github.com/vllm-project/afd-plugin/pull/782) expands
  [Ready](https://github.com/vllm-project/afd-plugin/blob/72bab6bfeed841797b4f341d6cce82e29926e392/.buildkite/cuda/test-ready.yml)
  to seven native/P2P plus four M2N NCCL V2-Lite cases on four L4 GPUs:
  eager, graph, graph + DBO and graph TP2 with standalone FFN service.
  The NCCL eager and graph + DBO cases use 128 GSM8K samples with a
  27% floor; inspect the actual selected cases, threshold, skips and
  teardown. [Weekly](https://github.com/vllm-project/afd-plugin/blob/72bab6bfeed841797b4f341d6cce82e29926e392/.buildkite/cuda/test-weekly.yml)
  retains the L4 NCCL device job and separate H100 coverage; a green L4
  gate does not qualify the SM90+ transports or every model.
- **Fabric identity must match physical topology.**
  [#765](https://github.com/vllm-project/afd-plugin/pull/765) replaces the
  mis-sized legacy NVML fabric structure with the versioned query in
  [network.py](https://github.com/vllm-project/afd-plugin/blob/72bab6bfeed841797b4f341d6cce82e29926e392/afd_plugin/connectors/gpu/deepep_m2n/network.py#L139-L174);
  require completed fabric state and successful status before trusting a
  clique ID. Review failed/unsupported-query fallback and multi-node
  within-rack versus inter-domain behavior separately; byte-layout fixtures
  are not NVL72 hardware qualification.

Both exact labels still exist; none of the 16 open PRs carries both.
Selection and the two historical adjudicated defect/fix pairs are unchanged.
This audit does not qualify other model integrations, other branches, a
current hosted Weekly result, upstream runtime tests, accelerator runs or
review accuracy.

## Historical bounded refresh, 2026-12-22 Asia/Shanghai

Main [`e2f04f43`](https://github.com/vllm-project/afd-plugin/commit/e2f04f4313366e6955fe4add1b39d3ab87338397)
is [six commits and 82 changed paths](https://github.com/vllm-project/afd-plugin/compare/ea479930aebc69fadce43e05c0c9c2dc5071333f...e2f04f4313366e6955fe4add1b39d3ab87338397)
after the previous audit, and 44 commits beyond the published
[v0.34.0rc1 prerelease](https://github.com/vllm-project/afd-plugin/releases/tag/v0.34.0rc1).
This bounded source refresh targets GPU DeepEP M2N wire and transport changes;
it does not claim review of all 82 paths or coverage of other branches.

- **The FFN kernel now determines the wire, not a recipe flag.**
  [#734](https://github.com/vllm-project/afd-plugin/pull/734) aligns the
  connector with vLLM's MoE executor contracts. The pinned
  [routed runner](https://github.com/vllm-project/afd-plugin/blob/e2f04f4313366e6955fe4add1b39d3ab87338397/afd_plugin/model_executor/ffn/gpu/routed_experts.py#L518-L566)
  binds every layer before deriving the wire format and `ExpertsSpec`;
  `connector_extra_config.payload_format` is now deprecated and ignored,
  not a switch that forces FP8. The [guide](https://github.com/vllm-project/afd-plugin/blob/e2f04f4313366e6955fe4add1b39d3ab87338397/docs/gpu/DEEPEP_M2N_CONNECTOR_USER_GUIDE.md#L87-L121)
  describes block-128 FP8 only when every bound kernel accepts that input,
  otherwise BF16, and expert-major alignment only when every layer can
  read grouped rows. Marlin is explicitly allowed on the Standard wire;
  other Standard kernels are rejected. Verify the logged per-layer kernel,
  chosen wire and alignment, the all-rank handshake, inactive `-1` routes,
  and zero-row participants. Do not apply the old explicit-payload or
  protocol-number rules below to newer heads. Treat [DeepSeek V4-Flash #739](https://github.com/vllm-project/afd-plugin/pull/739)
  and [Gemma 4 #724](https://github.com/vllm-project/afd-plugin/pull/724)
  as distinct model/kernel evidence; one model or wire does not validate
  another. The current guide explicitly carries forward rather than
  revalidates V4-Flash MXFP4/Marlin evidence across the new prepare/finalize path.
- **Second transport is experimental, with explicit acceptance boundaries.**
  [#686](https://github.com/vllm-project/afd-plugin/pull/686) adds
  `transport: nixl_afd` to the [lazy transport registry](https://github.com/vllm-project/afd-plugin/blob/e2f04f4313366e6955fe4add1b39d3ab87338397/afd_plugin/connectors/gpu/deepep_m2n/transport.py#L34-L49),
  retaining `afdep` as default. It requires NIXL AFD branch commit `2df93f25`
  at this pin, not stock NIXL. Check transport agreement, one ElasticBuffer
  per lane, connect-before-activate with unique lane keys, one exchange per
  lane, device count and padding on captured token-major receive, and
  collective drain/barrier before destroy. The [implementation](https://github.com/vllm-project/afd-plugin/blob/e2f04f4313366e6955fe4add1b39d3ab87338397/afd_plugin/connectors/gpu/deepep_m2n/nixl_afd.py#L171-L245)
  owns partial-build cleanup; non-default `num_sms`, `num_qps` and `network`
  are rejected for NIXL and combine SM handoff is unsupported. Review
  the paired roles and actual graph/stage/replay paths, not just an import
  or stand-in unit test. Author-reported one-node H100 GPU results were
  28 pass / 2 skip for NIXL versus 30 pass for afdep, with ten Qwen3-30B-A3B
  cases per transport; two GB200 nodes passed 12 NIXL multi-pod cases in
  the reported configuration. Separately, GB200 single-node NIXL had five
  FP8 DeepGEMM wire failures on an earlier revision; Humming, Marlin and
  combine handoff gaps remain tracked in [#735](https://github.com/vllm-project/afd-plugin/issues/735).
  Do not generalize these author measurements to all kernels, platforms,
  independently verified current-head CI or a transport speedup.
- **CI boundary:** the pinned [Ready](https://github.com/vllm-project/afd-plugin/blob/e2f04f4313366e6955fe4add1b39d3ab87338397/.buildkite/cuda/test-ready.yml)
  still uses L4 unit/E2E and [Weekly](https://github.com/vllm-project/afd-plugin/blob/e2f04f4313366e6955fe4add1b39d3ab87338397/.buildkite/cuda/test-weekly.yml)
  uses four H100 for DeepEP M2N device tests and separate Worker/service
  graph+DBO cases. L4 Ready does not exercise this SM90+ transport; the
  experimental NIXL option is not proof of a NIXL-specific Weekly run.
  Review against the current branch-local canonical skill and connector,
  FFN and model design contracts; record actual named CI jobs and skips.

Both exact labels still exist. Of 20 open PRs, none carries both labels.
The selector and the two historical defect/fix pairs are unchanged. This
was source inspection only; no upstream tests or accelerator runs, no new
adjudicated cases, and no review-accuracy or current Weekly-pass claim.

## Historical bounded refresh, 2026-12-15 Asia/Shanghai

[Source identities](audit-2026-12-15.json) pin main at
[`ea479930`](https://github.com/vllm-project/afd-plugin/commit/ea479930aebc69fadce43e05c0c9c2dc5071333f), 12 commits after the previous
audit and 38 beyond the published [v0.34.0rc1 prerelease](https://github.com/vllm-project/afd-plugin/releases/tag/v0.34.0rc1).
This is a targeted main-only refresh, not a review of all 126 changed paths.

- **AgentX is now a whole-deployment trace replay, not a performance result.**
  [#744](https://github.com/vllm-project/afd-plugin/pull/744) adds a harness that includes prefill and records
  client latency/throughput and server KV and queue metrics. For a performance
  claim, check both cells' locked dataset revision, context cap, seed, workload
  window, warmup and initial cache state. Record the actual prefill/decode
  hardware and concurrency separately: the shipped native and AFD load
  profiles deliberately use different concurrencies. An unmatched row is a
  measurement at that configuration, not an isolated AFD speedup.
- **Check raw artifacts, not just a table row.** The
  [summarizer](https://github.com/vllm-project/afd-plugin/blob/ea479930aebc69fadce43e05c0c9c2dc5071333f/tools/benchmarks/agentx/summarize.py)
  retains incomplete cells and lists missing metrics separately. A completed
  cell with missing measurements is not valid evidence for a conclusion
  that depends on those measurements. Read `run.env`, the client and server
  exports, and match metrics endpoints to roles. The reported GB200 native
  P/D smoke proves one harness path ran; it does not qualify the Ascend proxy
  path, provide an independently rerun comparison, or establish a speedup.
- **Documentation review:** the canonical review skill now explicitly checks
  same-PR semantic documentation updates, duplicated sources of truth, and
  stale references ([#732](https://github.com/vllm-project/afd-plugin/pull/732)). Load the skill at the
  reviewed revision rather than copying its rules here.

Both required labels still exist. None of the 13 open PRs had both
`high priority` and `ready` at this audit. The selector and historical
adjudication cases are unchanged; no upstream or device tests were run.

## Historical bounded refresh, 2026-12-08 Asia/Shanghai (later pin)

[Source identities](audit-2026-12-08-later.json) pin main at
[`0a437464`](https://github.com/vllm-project/afd-plugin/commit/0a437464a87419b390fe068dd0bd3723c4f5a763).
That tip is one commit and 47 changed paths after the earlier same-day pin
[`5b2242d`](https://github.com/vllm-project/afd-plugin/commit/5b2242d65df15d3a8f060b3f635b0dedb3084c17),
and 26 commits and 214 changed paths beyond the latest published
[v0.34.0rc1 prerelease](https://github.com/vllm-project/afd-plugin/releases/tag/v0.34.0rc1).
The following check is targeted and main-only. GitHub's Latest endpoint
still returns v0.26.0rc1; don't infer release coverage from main.

- **DeepEP M2N routed-experts FFN now runs vLLM's modular experts kernels.**
  [#680](https://github.com/vllm-project/afd-plugin/pull/680) removes AFD's
  connector-local DeepGEMM experts executor
  (`afd_plugin/connectors/gpu/deepep_m2n/{experts,deepgemm,fp8_quant}.py`).
  The routed runner builds the model inside
  `decomposed_routed_experts()` in
  `model_executor/ffn/gpu/routed_experts.py`, which requires a modular
  experts kernel; a monolithic `--moe-backend` fails before the weights
  load. `--moe-backend` reaches vLLM unchanged. The standalone FFN
  environment no longer pins Triton and no longer preflights a separate
  DeepGEMM install.
  The connector and the FFN experts meet in `connectors/metadata.py`:
  `RoutedRows`, the `LayerExperts` callable, and `ExpertsSpec`.
  `init_afd_connector` takes `experts_spec` in place of
  `local_experts`; `LocalExpertWeights` and `FFNLocalExperts` are
  gone. Handshake protocol is `deepep_m2n/7`: every rank adopts the
  receive layout from the agreed `ExpertsSpec.expert_alignment`.
  Alignment 128, for block-FP8 DeepGEMM with plain SiLU on SM90, selects
  the expert-major receive that grouped DeepGEMM reads in place.
  Alignment 1 selects the token-major receive and the kernel's `apply`,
  including DeepGEMM on Blackwell.
  `connector_extra_config.expert_backend` is an unknown key and is
  rejected. Do not restore a copied experts executor or a Triton pin from
  the earlier pin. Block-FP8 recipes set `--moe-backend deep_gemm` in
  `FFN_ARGS` only; vLLM rejects `deep_gemm` for Attention's
  unquantized experts if it is placed in `SERVE_ARGS`. On Hopper,
  `--moe-backend auto` with an FP8 payload fails the handshake because
  FlashInfer CUTLASS takes BF16 input only. The user guide also records
  Triton as GPU-tested for block FP8; that path is token-major, not the
  expert-major DeepGEMM receive.
  Route connector and FFN reviews through the updated design pages
  `docs/design/module/connector_contracts.md`,
  `docs/design/module/ffn_runtime.md`, and
  `docs/design/module/model_integration.md` at the reviewed head. The
  canonical `.agents/skills/review-pr` skill and `AGENTS.md` are
  unchanged from the earlier same-day pin. Earlier same-day notes on
  standalone FFN launch, payload agreement, Weekly Worker/service split,
  and NPU boundaries still apply where they do not conflict with this
  experts-kernel change.
  Author-reported unit, GPU, and E2E results in #680 are not runs
  performed by this audit, and no current green Weekly result was
  verified.

The label catalog still contains exact `high priority` and `ready`.
None of the 14 open PRs carries `high priority`. Selector behavior and
the two historical defect/fix pairs (four correlated outcomes) are
unchanged. No upstream tests, accelerator runs, or accuracy measurements
were performed for this refresh.

## Historical bounded refresh, 2026-12-08 Asia/Shanghai (earlier pin)

[Source identities](audit-2026-12-08.json) pin main at
[`5b2242d`](https://github.com/vllm-project/afd-plugin/commit/5b2242d65df15d3a8f060b3f635b0dedb3084c17).
Main is 25 commits and 196 changed paths beyond the latest published
[v0.34.0rc1 prerelease](https://github.com/vllm-project/afd-plugin/releases/tag/v0.34.0rc1).
The following checks are targeted and main-only. GitHub's Latest endpoint
still returns v0.26.0rc1; don't infer release coverage from main.

- **Review routing moved to branch-local design contracts.**
  [#712](https://github.com/vllm-project/afd-plugin/pull/712) and
  [#714](https://github.com/vllm-project/afd-plugin/pull/714) make the
  canonical skill route production paths through the frozen
  `docs/design/module/index.md`, its module pages, and each page's
  `validation_paths` and `upstream_refs`. Prior audit paths below are dated
  evidence, not current routing instructions. Read the canonical
  execution/safety and evidence references at the reviewed revision.
- **DeepEP M2N CUDA standalone FFN is now a supported recipe path.**
  [#692](https://github.com/vllm-project/afd-plugin/pull/692) selects
  `FFN_LAUNCH=faas` by default in the shared DeepEP M2N launcher;
  `worker` keeps the former `vllm serve` path. The service needs FFN TP=1,
  even expert placement and a registered routed-experts model. BF16 uses
  `payload_format: bf16`; supported block-FP8 (128×128) uses
  `fp8_block128_fp32` ([#698](https://github.com/vllm-project/afd-plugin/pull/698)).
  Review payload agreement where the connector parses it, not a
  second service-side check removed in
  [#717](https://github.com/vllm-project/afd-plugin/pull/717).
  Distinguish the FFN-only EP world from the shared M2N world. FFN
  readiness proves it is paired and receiving, not that Attention's
  graph is ready for traffic. Check an actual request after Attention
  health, then coordinated shutdown and resource release. A healthy
  isolated FFN is not a two-role acceptance result.
- **Weekly has separate Worker and service evidence.**
  [#708](https://github.com/vllm-project/afd-plugin/pull/708) wires three
  four-H100 Weekly steps: combined M2N/FFN device tests with `-m gpu`, and
  separate Qwen3 MoE 2A2F graph+DBO E2E cases for Worker and service.
  Verify the named step, exact built revision, selected cases, skips,
  role-specific outputs and teardown. Ready or a rendered YAML does not
  substitute for Weekly; one role implementation is not evidence for
  its twin. No current green Weekly result was verified in this audit.
- **Transport and NPU boundaries.**
  [#706](https://github.com/vllm-project/afd-plugin/pull/706) pins afdEP-comm
  v1.3.1; the DeepEP M2N registry still exposes only `afdep`.
  [#635](https://github.com/vllm-project/afd-plugin/pull/635) advances the
  separate GPU async NVSHMEM path, not registration in that transport
  table. [#693](https://github.com/vllm-project/afd-plugin/pull/693)
  documents DeepSeek V4.1 NPU text-only support with synchronous CAMP2P
  and gating on FFN; its A5 4A4F eager/graph smoke does not prove
  numerical parity or Async CAM layered support.

The label catalog still contains exact `high priority` and `ready`.
None of the 14 open PRs carries `high priority`. Selector behavior and
the two historical defect/fix pairs (four correlated outcomes) are
unchanged. No upstream tests, accelerator runs, or accuracy measurements
were performed for this refresh.

## Historical bounded refresh, 2026-12-01 Asia/Shanghai

[Source identities](audit-2026-12-01.json) pin the inspected main at
[`87262baa67`](https://github.com/vllm-project/afd-plugin/commit/87262baa6760fe70a71761e394a4373207dab913).
The comparison from November 24 lists 21 commits and 437 changed paths
(`git diff`; GitHub's compare file list caps at 300); only the contracts
below were audited. The latest published prerelease is
[v0.34.0rc1](https://github.com/vllm-project/afd-plugin/releases/tag/v0.34.0rc1)
at the same commit (published 09:54 AM Asia/Shanghai). There is no
main-only delta at this tip. The GitHub Latest endpoint still excludes
prereleases and returns v0.26.0rc1. The previous prerelease,
[v0.32.0rc1](https://github.com/vllm-project/afd-plugin/releases/tag/v0.32.0rc1),
is 71 commits behind. Do not apply these rules to an older review head or
to v0.32.0rc1.

- **vLLM 0.34 alignment.**
  [#654](https://github.com/vllm-project/afd-plugin/pull/654) and
  [#655](https://github.com/vllm-project/afd-plugin/pull/655) pin the
  runtime extra, `TARGET_VLLM_VERSION`, CI image tag, and version
  assertion to `0.34.0`. The installation table records vLLM
  `62d4bc3c` and vLLM-Ascend
  [`7dcdb690`](https://github.com/vllm-project/vllm-ascend/commit/7dcdb690caf879a17ab07382880d5773f5202e20),
  with tested CANN `9.3.0` / torch `2.10.0+cpu` / torch-npu
  `2.10.0.post7` and Triton Ascend `3.6.0.post2` / CAM `1.3.0`. The
  recorded A3 environment is the Ubuntu 22.04 arm64 nightly from
  [vLLM-Ascend build 45558867839](https://github.com/vllm-project/vllm-ascend/actions/runs/45558867839)
  (`quay.io/ascend/vllm-ascend@sha256:daa1bc6a1d780b49678ba49fa7f296cdad3d8a16a1994784c02c4754a2d4d562`).
  The canonical review-pr skill no longer quotes a stale 0.32 pin; use
  the values at the reviewed head. The ACL graph hook lives in
  `v1/worker/npu/mla_graph.py`; `compat/patches/npu/mla_graph.py` is
  gone. A PR that moves a pin without the gate, CI image tag, docs, and
  design pages together remains a finding.
- **DeepEP M2N selectable transports.**
  [#666](https://github.com/vllm-project/afd-plugin/pull/666) splits the
  connector (stage plan, handshake, control plane) from a transport that
  only moves rows. `connector_extra_config.transport` names the backend;
  the registry default is `afdep`, and at this tip only
  `AfdepCommTransport` is registered. The `afdep` extra is still
  afdEP-comm v1.2.1. Inspect `transport.py` and `afdep_comm.py` together
  with the connector, not a copied in-connector implementation. Prior
  role and rank agreement, lane teardown before destroying the owned
  transport group, and Weekly-not-Ready device evidence still apply; the
  two four-H100 Weekly M2N jobs in `test-weekly.yml` are unchanged.
- **GPU NVSHMEM building blocks are not a registered transport.**
  [#634](https://github.com/vllm-project/afd-plugin/pull/634) (labeled
  1/5) adds the `async_nvshmem` package and the opt-in `_C_gpu_async`
  extension. Those modules are not in the M2N `TRANSPORTS` registry or
  the connector factory. Host NVSHMEM unit tests are not M2N, Weekly, or
  Ready evidence.
- **NPU CAM async Mega (A5).**
  [#603](https://github.com/vllm-project/afd-plugin/pull/603) adds
  `CAMAsyncMegaAFDConnector` for DeepSeek-V4-Flash on A5. Construction
  requires A5 with BF16 activations, role `DP x TP` equal to that role's
  rank count, PP/CP=1, TP-aligned Attention token capacity, static FFN
  EP without SP, eager ModelRunnerV2, async DP, and Attention-side
  routing. Native DBO is Attention-only, with two Attention ubatches and
  an unbatched FFN. The user guide states that only host unit tests have
  run on the current 0.34 target; A5 build, accuracy, long-run
  communication progress, and E2E qualification remain pending. The
  retained `afd-dsv4-flash-mega-eager-2a2f` profile generates a
  configuration; it is not device-acceptance evidence.
- **Synchronous CAMP2P MXFP8 and native DBO.**
  [#506](https://github.com/vllm-project/afd-plugin/pull/506) adds
  `quant_mode=4` (E4M3 activation with an E8M0 MX scale) and native DBO
  on the V2 path. DBO needs Attention DP > 1, exactly two microbatches,
  and no speculative decoding; plain MLA graph+DBO still requires
  `FULL_DECODE_ONLY`. Mode 4 is rejected unless every rank is on A5,
  Attention and FFN rank counts match (1-32),
  `compute_gate_on_attention` is true, at least three AIV cores are
  present, the a2e operator accepts `x_scale` and `quant_mode`, and the
  startup handshake agrees on the mode and routing-id budget. Upgrade
  Attention and FFN together even for BF16: a mixed-version pair fails
  the handshake with a communication timeout. The A5 MXFP8 4A4F E2E case
  is a scenario definition, not a recorded passing device run.
- **Qwen3 MoE construction and M2N Attention routing.**
  [#624](https://github.com/vllm-project/afd-plugin/pull/624),
  [#650](https://github.com/vllm-project/afd-plugin/pull/650), and
  [#657](https://github.com/vllm-project/afd-plugin/pull/657) build the
  Qwen3 MoE Attention block through vLLM's constructor and, with the
  DeepEP M2N connector, run gate and top-k on Attention while FFN runs
  only the routed experts. `Qwen3_5MoeForConditionalGeneration` is in
  the Attention-routing architecture list. Follow the canonical
  model-integration overlay at the reviewed head.
- **Ready/Merge host tests were renamed with the afd_async operators.**
  The L2/L3 Simple unit steps now select
  `tests/npu/test_afd_async_{harness,performance,golden}.py` in place of
  the former `test_async_cam_*` paths. The two Ready GitHub checks
  remain `ready / Simple · Unit Test` and
  `ready / E2E · DeepSeekV2-Lite · GPU V2`. Verify both actual steps at
  the built commit.
- **Retired DeepSeek-V2 Async CAM and DeepSeek-V3.2 NPU recipes.**
  [#639](https://github.com/vllm-project/afd-plugin/pull/639) and
  [#673](https://github.com/vllm-project/afd-plugin/pull/673) remove the
  NPU DeepSeek-V2 Async CAM model modules and the DeepSeek-V3.2 NPU
  recipe trees. Do not route reviews through those paths. On NPU,
  DeepSeek V2 uses synchronous CAMP2P with the gate on FFN; DeepSeek V4
  owns the supported Attention-side gates.

The label catalog includes exact `high priority` and `ready`; none of the
23 open upstream PRs carried `high priority` at inspection, so the
personal daily selector has no candidates.

No upstream tests or accelerators were run for this refresh. The existing
network-free selector and historical corpus remain unchanged: two adjudicated
defect/fix pairs, four correlated outcomes, not reviewer-accuracy measurements.

## Historical bounded refresh, 2026-11-24 Asia/Shanghai

[Source identities](audit-2026-11-24.json) pin the inspected main at
[`6f2677c9`](https://github.com/vllm-project/afd-plugin/commit/6f2677c9fd81cebc89d525592d2766f6d52e36c2).
The comparison from November 17 lists 14 commits and 144 changed paths;
only the contracts below were audited. Main is 50 commits ahead of the
[v0.32.0rc1 prerelease](https://github.com/vllm-project/afd-plugin/releases/tag/v0.32.0rc1).
Do not apply these main-only updates to the RC or to an older review head.

- **DeepEP M2N transport and MoE runners.**
  [#588](https://github.com/vllm-project/afd-plugin/pull/588) switches to
  the afdEP-comm role API; the current extra pins v1.2.1, while the vLLM
  extra is still 0.32.0. At the reviewed head, trace role and rank agreement
  before collective warmup and teardown: a placement mismatch must be seen
  by all ranks, and lane teardown must precede destroying the owned transport
  group. [#593](https://github.com/vllm-project/afd-plugin/pull/593) and
  [#619](https://github.com/vllm-project/afd-plugin/pull/619) route CUDA model
  construction through the connector-selected runner in the native MoE
  factory. P2P does not run top-k locally; M2N does, and keeps local shared
  experts separate from remote routed experts. In graph/DBO changes, check
  microbatch output ownership and that TP padding rows remain unrouted.
  Use the canonical connector and model-integration overlays, not the former
  copied M2N MoE wrapper as the source of truth.
- **M2N device evidence is now wired into Weekly, not Ready.**
  [#592](https://github.com/vllm-project/afd-plugin/pull/592) configures two
  four-H100 Weekly jobs: the M2N device suite selected with `-m gpu` and
  Qwen3 MoE M2N 2A2F graph+DBO. The first job does not count the CPU-only
  cases. Confirm both named jobs on the built commit, the selected tests and
  skips, the exact dependency/image, and cleanup after results. A green
  Ready gate, a rendered Weekly config, or a pre-role-API run does not prove
  these two jobs passed on the current implementation.
- **Ascend DSpark acceptance.**
  [#606](https://github.com/vllm-project/afd-plugin/pull/606) adds opt-in A3
  eager, graph and PD-graph cases. Graph compares with a qualified
  matching eager run including service-runtime identity; PD graph compares
  against DSpark-off with matched topology. The instrumented graph runs must
  agree with the corresponding target. Require the case-level
  `acceptance_passed` and nonempty real-request replay evidence, not just
  capture or host checker success.
- **Standalone FFN service with PD.**
  [#578](https://github.com/vllm-project/afd-plugin/pull/578) adds standalone
  Qwen3 FFN service scenarios. [#622](https://github.com/vllm-project/afd-plugin/pull/622)
  moves consecutive per-rank status ports past HTTP role ports and around
  AFD/torchrun rendezvous ports, removing the harness's blanket prefill-role
  rejection. Port-plan checks are not evidence that a real PD+FFN deployment
  served requests with clean teardown.

No upstream tests or accelerators were run for this refresh. The existing
network-free selector and historical corpus remain unchanged: two adjudicated
defect/fix pairs, four correlated outcomes, not reviewer-accuracy measurements.

## Historical bounded refresh, 2026-11-17 Asia/Shanghai

[Source identities](audit-2026-11-17.json) pin the source examined for this
refresh. Upstream main is
[`0d6ec9e0`](https://github.com/vllm-project/afd-plugin/commit/0d6ec9e0feff45dfa30d88a1141bf86441f24ffc).
The comparison since November 10 covers 20 commits and 235 changed paths;
the checks below are targeted, not a line-by-line audit. The latest published
entry is still the
[v0.32.0rc1 prerelease](https://github.com/vllm-project/afd-plugin/releases/tag/v0.32.0rc1)
at `652e249872bc968fc645c68ba6683182e0f69368`, 36 commits behind main.
The GitHub Latest endpoint excludes prereleases and returns v0.26.0rc1,
which is marked non-prerelease there. The changes below are main-only.
Read the reviewed head before using any of these rules.

- **NPU DSpark:** [#545](https://github.com/vllm-project/afd-plugin/pull/545)
  adds native target and draft Attention graphs;
  [#589](https://github.com/vllm-project/afd-plugin/pull/589) moves draft
  capture/replay scopes into the speculator. The current validation requires
  DeepSeek-V4, matching target/draft TP and FFN TP=1. Draft-only graph mode
  (eager target) is rejected on Attention, and the draft query row budget
  still applies. The FFN graph remains independently configured as `FULL`;
  do not apply the Attention graph mode to it. Do not carry the earlier
  RC's eager-only rule onto main.
  Route to graph and DSpark overlays; inspect native capture ownership,
  request/phase restoration and real replay evidence, not just launch flags.
- **NPU connector ownership:** [#503](https://github.com/vllm-project/afd-plugin/pull/503)
  moves synchronous CAM into `afd_plugin/connectors/npu/camp2p/` with an
  external-routing path: synchronous DeepSeek-V4, TP1, BF16, no DBO,
  and matching Attention-side routing settings on both roles. Inspect the
  producer/consumer metadata contract in that package instead of the former
  `camp2p.py` named by the canonical connector reference.
  [#587](https://github.com/vllm-project/afd-plugin/pull/587) and
  [#590](https://github.com/vllm-project/afd-plugin/pull/590) place Async CAM
  executors and Attention DBO/layout helpers under
  `connectors/npu/async_cam_runtime/`. Follow the frozen head's connector
  ownership before applying the worker or graph overlays.
- **GPU DeepEP M2N:** [#564](https://github.com/vllm-project/afd-plugin/pull/564)
  tears down lane groups before the owned transport group, not the
  borrowed bootstrap group;
  [#586](https://github.com/vllm-project/afd-plugin/pull/586) loads the DeepGEMM
  bundled in vLLM CUDA instead of depending on a standalone install; the
  runtime vLLM pin remains 0.32.0. Route dependency checks through installation,
  CI image and the expert backend actually used. After
  [#585](https://github.com/vllm-project/afd-plugin/pull/585), use the current
  23-case suite (two without a GPU, up to four SM90+ GPUs) and check that
  post-result hangs fail teardown. It runs outside CI; do not count the
  ready routing helper as multi-rank transport evidence.
- **E2E and CI:** [#561](https://github.com/vllm-project/afd-plugin/pull/561)
  moves 48 single-deployment cases to model-owned definitions while retaining
  pytest node IDs and the 15 unique CI-selected IDs. The 10 GPU multi-pod
  cases use their model's Case and the local executor; this is not evidence
  of a cross-pod run. A debug `run.json` or a host stub run does not satisfy
  device acceptance; confirm `acceptance_passed=true`, intended case/ranks,
  and phase evidence on the Case path. Check cleanup separately for the
  dedicated Async CAM Pull MegaMoE path, where pytest can pass despite an
  exit or cleanup failure after workload and execution checks. [#594](https://github.com/vllm-project/afd-plugin/pull/594)
  lets the two ready steps publish distinct GitHub checks through the
  Buildkite GitHub App: `ready / Simple · Unit Test` and
  `ready / E2E · DeepSeekV2-Lite · GPU V2`. The aggregate status is unchanged.
  Verify both actual steps at the built commit; missing step checks are not
  proof that the build did not start.

The label catalog includes exact `high priority` and `ready`; none of the
15 open upstream PRs carried `high priority` at inspection. All 13 open
personal-skills PR file lists, including #6 and #17, were checked for overlap;
none touch this AFD supplement. No upstream code, test or accelerator was
executed. The existing offline selection and adjudication fixtures cover
two historical defect/fixed pairs, not current reviewer accuracy.

## Historical bounded refresh, 2026-11-10 Asia/Shanghai

This section supersedes older dated runtime assumptions below; it does not
replace the canonical review skill. [Source identities](audit-2026-11-10.json)
record this bounded inspection. Personal skills main was
`4c89c31db3addafbfc9f129c3102a2869242c428`; upstream main was
[e58fdec5876782b9c6a03683416611deea42af92](https://github.com/vllm-project/afd-plugin/commit/e58fdec5876782b9c6a03683416611deea42af92)
(2026-11-09 22:32:16 Asia/Shanghai). The complete comparison contains 21
commits and 274 changed paths after the November 3 pin (53 added, 184
modified, 17 removed, 20 renamed; the compare file list is under the 300-file
truncation limit). Targeted contracts were inspected, not every changed line.
Latest GitHub Release is now
[v0.32.0rc1](https://github.com/vllm-project/afd-plugin/releases/tag/v0.32.0rc1)
(published 2026-11-04 22:08:42 Asia/Shanghai, `prerelease: true`). The tag is a
lightweight tag: the git ref object type is commit
`652e249872bc968fc645c68ba6683182e0f69368` (`fix(npu): keep profile routing
decisions inside an opaque op`, #500), not an annotated tag object. Main is
16 commits / 250 paths ahead of that RC; those 16 commits are **main-only**,
not released guarantees. Ancestry is confirmed: the five commits after
`c0e56c43` through #500 are in the RC (compare pin...RC is ahead_by 5,
behind_by 0, 56 paths).

- The canonical review skill was refreshed on main in #547 after the RC, so
  its current blob `c15faf1017b42950c4bf6a65c5eb38b2ca03fc00` is main-only
  until a later release includes it. Migration PR #420 stays closed unmerged;
  load current main rather than a closed migration branch. The skill points at
  `docs/UT_MAINTENANCE.md` and `docs/installation.md` for test rules and pins.
  It still lists "experimental FFN two-stream" as an FFN execution variant;
  that wording predates #550, which removed the implementation on current
  main. Resolve two-stream status from the reviewed head, not from the skill
  prose alone.
- Complete skills open-PR enumeration found 13 PRs (#28, #24, #22, #21, #20,
  #17, #15, #14, #13, #11, #9, #6, #4). PR #6 and #17 retain heads
  `68d7b38df04c382e9e51c9fde28428181d3bc5a8` and
  `f01a5df38f337e65d80f420e6b22e0b30a5237af`; their complete file lists (PR #6:
  four vllm-omni-review files; PR #17: 18 files under omni skills, shared
  manifests, README, AGENTS.md, and `tests/test_helpers.py`) do not overlap
  these AFD-only changes. Shared manifests/routing and other projects remain
  untouched.
- The label catalog still contains both `high priority` and `ready`. No open
  PRs currently carry `high priority` (ready alone does not qualify), so there
  is no high-priority coverage set for this pass.

### Current contracts to rediscover

Released in or at v0.32.0rc1 (the five commits after the November 3 pin
through #500):

- NPU DSpark is no longer limited to legacy non-layered W4A8 FFN.
  [#525](https://github.com/vllm-project/afd-plugin/pull/525) enables DSpark
  target and draft layered experts;
  [#532](https://github.com/vllm-project/afd-plugin/pull/532) runs those
  experts on the existing FFN FULL graph.
  [feature_validation.py](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/afd_plugin/compat/npu/feature_validation.py)
  still requires DeepSeek-V4, eager Attention/draft proposal, and target/draft
  TP=1, and keeps draft query capacity within `max_num_batched_tokens`. FFN
  may replay its expert transaction in FULL; Attention and native draft
  proposal stay eager.
  [deepseek_v4_dspark.py](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/afd_plugin/model_executor/models/npu/deepseek_v4_dspark.py)
  exposes `get_async_cam_layered_weights` onto the existing FFN runner. The
  [AFDDSparkSpeculator](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/afd_plugin/v1/worker/npu/dspark_speculator.py)
  blob is unchanged. Source acceptance of these gates is not NPU accuracy or
  speculative-acceptance proof; this path was not executed here.
- [#527](https://github.com/vllm-project/afd-plugin/pull/527) adds W8A8
  support in Async CAM layered execution;
  [#528](https://github.com/vllm-project/afd-plugin/pull/528) restores SwiGLU
  limits for layered W4A8 FFNs (configured limit `10.0`; layered W8A8 stays
  unclipped). These are in the RC.
- [#500](https://github.com/vllm-project/afd-plugin/pull/500) keeps profile
  routing decisions inside an opaque op (the RC tip).

Main-only after `652e2498` (not released guarantees):

- The root
  [README](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/README.md)
  is now a short entry point. Installation pins and the support matrix moved
  to
  [docs/installation.md](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/docs/installation.md)
  and
  [docs/support.md](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/docs/support.md).
  [pyproject.toml](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/pyproject.toml)
  still pins optional runtime `vllm==0.32.0`;
  [compat/vllm.py](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/afd_plugin/compat/vllm.py)
  is unchanged and still asserts `TARGET_VLLM_VERSION = "0.32.0"`. The
  `afdep` extra now pins `afdep-comm @ …@v1.1.0` (the RC and the November 3
  pin still used commit `2b74d574e9d25cc794de8d2359f815fcfb48955a`).
  Installation evidence in `docs/installation.md` names vLLM `0.32.0` /
  `5df63a7203cdb9328d824a27b682e77c7b9928be` and vLLM-Ascend
  `bd42eea01d8312c4df469fabaed45f77a12df4d3`, plus a tested
  CANN/torch/torch-npu stack. A supported source pair is not a released
  Ascend wheel/container or proof of arbitrary-version compatibility.
- `docs/npu/TESTING.md` was removed. Current testing and documentation
  contracts are
  [docs/UT_MAINTENANCE.md](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/docs/UT_MAINTENANCE.md)
  (linked from
  [AGENTS.md](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/AGENTS.md)),
  [tests/npu/README.md](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/tests/npu/README.md)
  (NPU runtime and operator tests; device tests remain outside CI),
  [docs/README.md](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/docs/README.md)
  (documentation index), and
  [.buildkite/cuda/test-ready.yml](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/.buildkite/cuda/test-ready.yml)
  (L2 ready: CPU unit selection plus `tests/gpu/test_attention_routing.py` on
  `l4_1`, and the seven-case DeepSeek-V2-Lite GPU E2E gate on `l4_4`). Do not
  cite `docs/npu/TESTING.md` as a current-tip source.
- [DeepEPM2NAFDConnector](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/afd_plugin/connectors/factory.py)
  remains registered beside P2P/CAM connectors.
  [#555](https://github.com/vllm-project/afd-plugin/pull/555) adds flexible
  Attention/FFN placement across pods.
  [layout.py](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/afd_plugin/connectors/gpu/deepep_m2n/layout.py)
  and the
  [user guide](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/docs/gpu/DEEPEP_M2N_CONNECTOR_USER_GUIDE.md)
  accept either an FFN-prefix placement or a per-domain layout where every pod
  holds the same FFN count (`N x <a>A<f>F`); mixed FFN counts or unequal pod
  sizes are rejected.
  [Recipes](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/recipe/gpu/DeepEPM2NAFDConnector/README.md)
  document `multipod_4a1f_4a1f_graph.sh` for that symmetric case.
  [validation.py](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/afd_plugin/validation.py)
  still requires `compute_gate_on_attention=true`, FFN TP=1, and
  Attention-routing architectures `Qwen3MoeForCausalLM` or
  `DeepseekV2ForCausalLM`. Handshake-owned checks (payload, shapes, SM90+, EP
  layout, weight format) are not replaced by CPU unit coverage. Docs/unit
  presence is not GPU throughput, multi-node, or DeepGEMM correctness.
- Async CAM on current main:
  [#538](https://github.com/vllm-project/afd-plugin/pull/538) makes layered
  GMM the only Async CAM FFN path;
  [#550](https://github.com/vllm-project/afd-plugin/pull/550) removes FFN
  two-stream execution
  (`afd_plugin/v1/worker/npu/async_ffn_two_stream.py` is gone on the tip; the
  file was still present at the RC).
  [#517](https://github.com/vllm-project/afd-plugin/pull/517) adds opt-in
  pull-based MegaMoE (`ffn_mega_moe`, default false) via
  [async_cam_mega.py](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/afd_plugin/model_executor/npu/async_cam_mega.py),
  which requires per-channel W4A8/W8A8 weights.
  [#551](https://github.com/vllm-project/afd-plugin/pull/551) clarifies
  session ownership in
  [async_cam_session.py](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/afd_plugin/connectors/npu/async_cam_runtime/async_cam_session.py):
  Push keeps a per-stage FIFO; Pull owns one in-flight Attention window and
  the fused FFN transaction. Pull may split one expert across receive rounds,
  so `validate_graph_capacity` and feature validation allow a receive capacity
  smaller than `max_num_batched_tokens` only when row slicing / MegaMoE is
  selected. The
  [CAM async user guide](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/docs/npu/CAM_ASYNC_CONNECTOR_USER_GUIDE.md)
  documents these contracts. None of this was executed here.
- The canonical
  [review-pr skill](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/.agents/skills/review-pr/SKILL.md)
  (#547) and
  [tests-docs-checklist](https://github.com/vllm-project/afd-plugin/blob/e58fdec5876782b9c6a03683416611deea42af92/.agents/skills/review-pr/references/checks/tests-docs-checklist.md)
  describe the current CI and docs evidence contract, including the
  `test-ready` selection above and `docs/UT_MAINTENANCE.md`. That refresh is
  main-only. New review-pr references include `dspark-draft.md` and
  `e2e-harness.md` (inspected as present; not separately byte-pinned).
- [#533](https://github.com/vllm-project/afd-plugin/pull/533) simplifies
  deploy-afd-k8s readiness, timeouts, and recipe parsing;
  [#556](https://github.com/vllm-project/afd-plugin/pull/556) updates the
  WeChat QR;
  [#557](https://github.com/vllm-project/afd-plugin/pull/557) adds path-based
  PR labels. These were not treated as review-skill contracts in this pass.

### Maintenance validation and limits

The AFD selector contract is unchanged: exact `high priority` (plus `ready`
when present in the catalog), new-head evidence, ten-distinct-PR Asia/Shanghai
day cap, case-insensitive owner/repository normalization, and delivery
deduplication. No selector code change in this pass.

The existing corpus remains two adjudicated defect families / four defect-clean
outcomes; twenty-five unique tip source artifacts were byte-verified against
pinned Git blobs and SHA-256 hashes. Four of the previous fourteen sources are
unchanged at the new tip (same blob as the November 3 pin):
`afd_plugin/compat/vllm.py`, `afd_plugin/connectors/factory.py`,
`afd_plugin/v1/worker/npu/dspark_speculator.py`, and
`.agents/skills/run-vllm-bench-k8s/SKILL.md`. No new adjudicated cases,
upstream tests, model inference, GPU/NPU execution or cluster deployment were
performed. Historical audits and `adjudicated-cases.json` are preserved.

Validation: the full personal-repository suite passed 266 network-free tests,
including 37 AFD daily tests (32 selector, four corpus/audit metadata, one
temporary-directory install/idempotence/conflict). All 24 skill frontmatters,
JSON/Python parsing (16 JSON files, 29 Python files), affected local links,
and diff whitespace passed. Twenty-five current-source files were
byte-verified against Git blob and SHA-256 pins. These fixture and packaging
checks are not upstream runtime tests or accuracy measurements. Installation
occurred only in temporary test directories.

## Historical bounded refresh, 2026-11-03 Asia/Shanghai

This historical section is superseded by the 2026-11-10 refresh above; it does
not replace the canonical review skill. [Source identities](audit-2026-11-03.json)
record this bounded inspection. Personal skills main was
`801da342d934a5d8bca67a49d4b480d3b0577b2d`; upstream main was
[c0e56c43e8a2f57ec164100c9d7e48e9a8588742](https://github.com/vllm-project/afd-plugin/commit/c0e56c43e8a2f57ec164100c9d7e48e9a8588742).
The complete comparison contains 8 commits and 182 changed paths after the
October 27 pin. Targeted contracts were inspected, not every changed line.
Latest release remains
[v0.30.0rc1](https://github.com/vllm-project/afd-plugin/releases/tag/v0.30.0rc1)
(October 19, tag commit `9fcdbd1ff64698785fa0dcf2c61a817fd60f9f06`); main is
24 commits / 287 paths ahead of that RC. The new changes below are
**main-only**, not released guarantees.

- The canonical review skill's blob remains
  `81d94c95de61d37931111e770a791d1c0a2e5663`. Migration PR #420 stays closed
  unmerged; load current main rather than a closed migration branch.
- Complete skills open-PR enumeration found 13 PRs. PR #6 and #17 retain heads
  `68d7b38df04c382e9e51c9fde28428181d3bc5a8` and
  `f01a5df38f337e65d80f420e6b22e0b30a5237af`; their complete file lists do not
  overlap these AFD-only changes. Shared manifests/routing and other projects
  remain untouched.
- The label catalog still contains both `high priority` and `ready`. No open
  PRs currently carry `high priority` (ready alone does not qualify), so there
  is no high-priority coverage set for this pass.

### Current contracts to rediscover

- [Dependency metadata](https://github.com/vllm-project/afd-plugin/blob/c0e56c43e8a2f57ec164100c9d7e48e9a8588742/pyproject.toml)
  now pins optional runtime `vllm==0.32.0` (was 0.30.0) and the `afdep` extra to
  `afdep-comm @ …@2b74d574e9d25cc794de8d2359f815fcfb48955a`.
  [compat/vllm.py](https://github.com/vllm-project/afd-plugin/blob/c0e56c43e8a2f57ec164100c9d7e48e9a8588742/afd_plugin/compat/vllm.py)
  asserts exactly `TARGET_VLLM_VERSION = "0.32.0"`.
  [README installation evidence](https://github.com/vllm-project/afd-plugin/blob/c0e56c43e8a2f57ec164100c9d7e48e9a8588742/README.md)
  names vLLM `0.32.0` / `5df63a7203cdb9328d824a27b682e77c7b9928be` and
  vLLM-Ascend `bd42eea01d8312c4df469fabaed45f77a12df4d3`. A supported source
  pair is not a released Ascend wheel/container or proof of arbitrary-version
  compatibility; earlier 0.30 pin statements are stale for current main.
- [DeepEPM2NAFDConnector](https://github.com/vllm-project/afd-plugin/blob/c0e56c43e8a2f57ec164100c9d7e48e9a8588742/afd_plugin/connectors/factory.py)
  is registered beside P2P/CAM connectors.
  [User guide](https://github.com/vllm-project/afd-plugin/blob/c0e56c43e8a2f57ec164100c9d7e48e9a8588742/docs/gpu/DEEPEP_M2N_CONNECTOR_USER_GUIDE.md)
  and [recipes](https://github.com/vllm-project/afd-plugin/blob/c0e56c43e8a2f57ec164100c9d7e48e9a8588742/recipe/gpu/DeepEPM2NAFDConnector/README.md)
  document Hopper SM90+ expert-routed M2N via afdEP-comm DeepEP + DeepGEMM.
  [validation.py](https://github.com/vllm-project/afd-plugin/blob/c0e56c43e8a2f57ec164100c9d7e48e9a8588742/afd_plugin/validation.py)
  requires `compute_gate_on_attention=true`, FFN TP=1, and Attention-routing
  architectures `Qwen3MoeForCausalLM` or `DeepseekV2ForCausalLM` (DeepSeek-V2-Lite
  recipes landed in #518). Handshake-owned checks (payload, shapes, SM90+, EP
  layout, weight format) are not replaced by CPU unit coverage. The README
  connector-table note that still says "Qwen3 MoE only" lags the guide and
  validator; resolve model support from validation + guide at the review target.
  Docs/unit presence is not GPU throughput, multi-node, or DeepGEMM correctness.
- NPU [DSpark eager A/F](https://github.com/vllm-project/afd-plugin/blob/c0e56c43e8a2f57ec164100c9d7e48e9a8588742/afd_plugin/model_executor/models/npu/deepseek_v4_dspark.py)
  patches role-local draft construction; the
  [AFDDSparkSpeculator](https://github.com/vllm-project/afd-plugin/blob/c0e56c43e8a2f57ec164100c9d7e48e9a8588742/afd_plugin/v1/worker/npu/dspark_speculator.py)
  scopes native proposal under the Attention AFD context and keeps the physical
  draft KV block size.
  [NPU feature validation](https://github.com/vllm-project/afd-plugin/blob/c0e56c43e8a2f57ec164100c9d7e48e9a8588742/afd_plugin/compat/npu/feature_validation.py)
  limits DSpark to DeepSeek-V4, eager target/draft, TP=1, legacy (non-layered
  W4A8) FFN, and draft query capacity within `max_num_batched_tokens`. Source
  acceptance of these gates is not NPU accuracy or speculative-acceptance proof;
  this path was not executed here.
- [#465](https://github.com/vllm-project/afd-plugin/pull/465) adds the
  [run-vllm-bench-k8s](https://github.com/vllm-project/afd-plugin/blob/c0e56c43e8a2f57ec164100c9d7e48e9a8588742/.agents/skills/run-vllm-bench-k8s/SKILL.md)
  skill for one-run GPU colocation recipe benchmarking via `vllm bench serve`.
  Skill prose is workflow guidance, not a completed benchmark or published
  number from this maintenance pass. WeChat QR (#521) is asset-only.

### Maintenance validation and limits

The AFD selector contract is unchanged: exact `high priority` (plus `ready`
when present in the catalog), new-head evidence, ten-distinct-PR Asia/Shanghai
day cap, case-insensitive owner/repository normalization, and delivery
deduplication. No selector code change in this pass.

The existing corpus remains two adjudicated defect families / four defect-clean
outcomes; fourteen unique tip source artifacts were byte-verified against pinned
Git blobs and SHA-256 hashes. No new adjudicated cases, upstream tests, model
inference, GPU/NPU execution or cluster deployment were performed. Historical
audits and `adjudicated-cases.json` are preserved.

Validation: the full personal-repository suite passed 265 network-free tests,
including 37 AFD daily tests (32 selector, four corpus/audit metadata, one
temporary-directory install/idempotence/conflict). All 24 skill frontmatters,
JSON/Python parsing, affected local links, and diff whitespace passed. Fourteen
current-source files were byte-verified against Git blob and SHA-256 pins.
These fixture and packaging checks are not upstream runtime tests or accuracy
measurements. Installation occurred only in temporary test directories.

## Historical bounded refresh, 2026-10-27 Asia/Shanghai

This historical section is superseded by the 2026-11-03 refresh above; it does
not replace the canonical review skill. [Source identities](audit-2026-10-27.json)
record that bounded inspection. Personal skills main was
`93563df3abba4849ac60489e4bef05da14d1a1c3`; upstream main was
[2bcd76fcf318dda123124f4cfb1d08302f8a1ec9](https://github.com/vllm-project/afd-plugin/commit/2bcd76fcf318dda123124f4cfb1d08302f8a1ec9).
The complete comparison contains 12 commits after the October 20 pin. Targeted
contracts were inspected, not every changed line. Latest release remains
[v0.30.0rc1](https://github.com/vllm-project/afd-plugin/releases/tag/v0.30.0rc1)
(October 19); the new changes below are **main-only**, not released guarantees.

- The canonical review skill's blob is unchanged. Migration PR #420 is closed
  unmerged; use current main rather than treating its branch as a fallback.
- Current `AGENTS.md` removed test-line budgets and the supporting baseline/hook.
  Earlier audit statements that those budgets apply are no longer current.
- Experimental FFN two-stream is off by default. Host ordering/lifetime tests do
  not establish native device safety, graph execution, overlap, or performance;
  the runtime documentation still requires device qualification. Keep this
  distinction when checking two-slot/two-stream and four-FULL-graph claims.
- Legacy `async_moe_ubatching`, `async_moe_num_ubatches`, and `async_moe_split`
  connector extras were removed. Native Attention DBO owns splitting; unknown
  extras are rejected. Connector extras now participate in configuration hashing.
- GPU P2P FFN peer exchanges use grouped NCCL receives/sends, including a single
  peer. Check peer wire order, stable buffers and output slicing rather than
  treating grouping as independently verified performance improvement.
- Multi-pod E2E explicitly disables MRV2 execution-evidence collection. Its
  accuracy-only success does not demonstrate graph replay or DBO execution.
- Layered W2/W13 validation is a supplied operator-only A3 report with three
  independent ABBA groups, not our execution. The rebased checkout was not
  separately rebuilt; do not sum cross-node gains or infer full-model throughput
  or long-running memory safety.

### Local selector repair and validation limits

The previously case-sensitive delivered-history identity could treat uppercase
GitHub owner/repository spelling as a different repository, bypassing covered-head
deduplication and the ten-distinct-PR daily cap. Normalize valid identities and
reject malformed ones as unknown. Two added test methods cover mixed-case
covered heads/cap history and malformed identities. On the old helper, the same
37-test suite produced three failures; on the repaired helper all 37 pass.
The full network-free repository suite passes 256 tests. These are helper and
packaging results, not production savings or review-accuracy measurements.

The existing corpus remains two adjudicated defect families / four defect-clean
outcomes; eight unique full source artifacts were reread and matched their pinned
Git blobs and SHA-256 hashes. No new adjudicated cases, upstream tests, model
inference, GPU/NPU execution or cluster deployment were performed. Complete
skills open-PR enumeration found 13 PRs; PR #6 and #17 file sets do not overlap
these AFD changes. Shared manifests/routing and other projects remain untouched.

## Historical bounded refresh, 2026-10-20 Asia/Shanghai

This section supersedes the dated runtime assumptions below, not the canonical
review skill. The earlier audit and defect/fixed-clean corpus remain historical
records; do not apply their old runner paths to a current deployment.
[Source identities](audit-2026-10-20.json) pin 15 reference/implementation files
by commit, Git blob, SHA-256, and byte length. Byte verification is not full
semantic coverage of every file or an upstream execution result.

### Release boundary and overlap

- Personal repository main inspected: `2a42d199ab94316023661d9d5309a1b818dc671b`.
- AFD main inspected: [0fff229b592bc489c8857cdabc39f247687acaf5](https://github.com/vllm-project/afd-plugin/commit/0fff229b592bc489c8857cdabc39f247687acaf5),
  27 commits after the previous audit. The full comparison's 27 commit entries
  were enumerated; only the runtime, review-guidance and test-contract surfaces
  described here were inspected in depth, not every changed line.
- [v0.30.0rc1](https://github.com/vllm-project/afd-plugin/releases/tag/v0.30.0rc1)
  was published 2026-10-19 08:05:42 UTC with `prerelease: true`, no attached
  release assets, and tag commit `9fcdbd1ff64698785fa0dcf2c61a817fd60f9f06`.
  This RC includes the GPU/NPU MRV2 migration. Main is four commits beyond it:
  removal of unused PP adaptations (#469), test conventions (#470), unit-test
  consolidation (#467), and backend-aware sequence-parallel tests (#472).
  Do not describe these four changes as part of that released tag.
- PR420 remains open at `fbd0e5eb47128771994e0e9530fc230693d97b0a`.
  Canonical review content already exists on main; the proposed branch is not
  a mandatory replacement. The main checklist still says vLLM 0.26.0, asks for
  V1/V2 parity and says GPU V2 is gated off. Those statements conflict with
  current implementation. Resolve current compatibility from code and target
  dependency pins; do not reject a valid MRV2-only change using stale prose.
- Personal PR6 and PR17 remain open at the heads recorded below. All 13 open
  personal PRs were enumerated; PR6's four files and PR17's 19 files were
  inspected for path overlap. Neither touches this AFD supplement or selector.
  No existing PR, human edit, manifest or other project's policy is replaced.

### Runtime facts to revalidate at the review target

- [Dependency metadata](https://github.com/vllm-project/afd-plugin/blob/0fff229b592bc489c8857cdabc39f247687acaf5/pyproject.toml)
  pins optional runtime `vllm==0.30.0`.
  [Installation evidence](https://github.com/vllm-project/afd-plugin/blob/0fff229b592bc489c8857cdabc39f247687acaf5/README.md)
  names vLLM `ced6857afa0ea7b2e3f0846a62e1394e90f15607` and vLLM-Ascend
  `8d4409d6256d8a6729140ddcc0d1889e3f96cdd6`. A supported source pair is not
  proof of a released Ascend wheel/container or compatibility with arbitrary
  versions.
- [Deployment validators](https://github.com/vllm-project/afd-plugin/blob/0fff229b592bc489c8857cdabc39f247687acaf5/afd_plugin/validation.py)
  reject non-V2 GPU and NPU configurations. Both roles require the paired MRV2
  deployment, but GPU FFN remains an AFD-owned connector-driven runner, not
  native scheduler-driven MRV2 execution. PP/PCP/DCP sizes remain one; role
  ranks must equal DP times TP. Deleted V1 paths are not current fallback tests.
- [CUDA graph policy](https://github.com/vllm-project/afd-plugin/blob/0fff229b592bc489c8857cdabc39f247687acaf5/afd_plugin/v1/worker/cuda_graph.py)
  permits eager or FULL_DECODE_ONLY, with exactly two ubatches when enabled.
  NPU synchronous CAMP2P accepts eager/FULL/FULL_DECODE_ONLY; native DBO needs
  two ubatches, Attention DP greater than one, and no speculative decoding.
  [NPU feature validation](https://github.com/vllm-project/afd-plugin/blob/0fff229b592bc489c8857cdabc39f247687acaf5/afd_plugin/compat/npu/feature_validation.py)
  further requires FULL_DECODE_ONLY for plain MLA graph plus DBO. Do not
  flatten these model/connector-specific constraints into one platform matrix.
- Async CAM requires eager Attention with Attention-side gating and async DP.
  Its native DBO is Attention-only with two ubatches, including DP1. Independent
  FFN FULL is a separate, narrow W4A8 runtime contract, not blanket Async CAM
  graph support. Model, topology, device operator and cleanup evidence remain
  necessary; source acceptance of a flag is not proof of working hardware.
- PR421's Kubernetes recipes are now merged and included in v0.30.0rc1, unlike
  their open-proposal status in the earlier audit. This does not establish that
  every deployment variant has an executed Kubernetes acceptance test.

### Current testing guidance and limits

[Current AGENTS.md](https://github.com/vllm-project/afd-plugin/blob/0fff229b592bc489c8857cdabc39f247687acaf5/AGENTS.md)
requires behavior/seam tests, shared fakes, mirrored source layout, and CPU-only
unit collection without torch/vLLM using guarded runtime imports. It forbids
production-Python substring assertions; test-line budgets and ownership also
apply. Historical AST/excerpt fixtures in this personal repository adjudicate
old defects only and are not a substitute for upstream behavior tests.

[Ready CI](https://github.com/vllm-project/afd-plugin/blob/0fff229b592bc489c8857cdabc39f247687acaf5/.buildkite/cuda/test-ready.yml)
selects non-GPU/non-runtime unit tests plus seven named DeepSeek-V2-Lite cases
in the GPU V2 job, including `baseline-graph` and six `afd-v2-*` cases. [NPU testing](https://github.com/vllm-project/afd-plugin/blob/0fff229b592bc489c8857cdabc39f247687acaf5/docs/npu/TESTING.md)
distinguishes real stream/event contract tests from transport and checkpoint
accuracy. Completed nonempty two-stage replays during actual requests, not
capture/profile/padded-only execution, qualify the stated graph+DBO gate.
DSV4 synchronous profiles with `check_answer=False` establish liveness, not
output correctness. Test #472's reported Ascend suite totals are author evidence,
not tests executed by this maintenance pass.

The existing two purposively selected defect/fixed-clean pairs (four correlated
outcomes), selection policy, ten-PR cap, and delivery ledger contract are
unchanged. No upstream PR review or daily queue execution was performed. No
GPU/NPU execution, model accuracy/performance measurement, distributed teardown,
Kubernetes deployment, or private project audit was performed.

Validation: the full personal-repository suite passed 250 network-free tests,
including 30 AFD selector cases, four AFD corpus/audit metadata checks, and the
AFD temporary-directory install/idempotence/conflict test. All 24 skill
frontmatters, JSON/Python parsing, affected local links, manifest/routing tests,
shell syntax and diff whitespace passed. Fifteen current-source files and eight
historical corpus files were byte-verified against Git blob and SHA-256 pins.
These fixture and packaging checks are not upstream runtime tests or accuracy
measurements. Installation occurred only in temporary test directories.

## Sources and overlap, inspected 2026-10-06 Asia/Shanghai

- Personal main baseline: `874421b1c16a14de54e497b29c33959353f067cd`
- AFD main: [9cae2d2ddaae7e1752fc12ead577d59540b17f27](https://github.com/vllm-project/afd-plugin/commit/9cae2d2ddaae7e1752fc12ead577d59540b17f27)
- Latest published release: [v0.26.0rc1](https://github.com/vllm-project/afd-plugin/releases/tag/v0.26.0rc1),
  published 2026-08-19, tag commit `85e826ed8239dd9d8032375bb84a56116e24f0e0`.
  GitHub marks it `prerelease: false`, but its RC name is retained here; do not
  relabel it a fully validated stable release. Main is 63 commits ahead
- Last main review-skill edit: `76bd189c38a9d740bda5627be246f70da75160f4` (PR363), 20 main commits behind.
  This is source-edit history, not a previous complete-audit pin. No prior
  complete AFD audit ledger was present in this personal skill. This pass starts
  a bounded record rather than claiming all intervening architecture was audited
- The canonical review skill already exists on main. [PR420](https://github.com/vllm-project/afd-plugin/pull/420)
  is an open enhancement, pinned here at `fbd0e5eb47128771994e0e9530fc230693d97b0a`.
  It preserves AFD module routing and adds target-version and optional reviewer
  safeguards. Identify use of those enhancements as proposed-source use, never
  as merged policy. Load instructions and references from the same resolved SHA.
  Main SKILL Git blob: `81d94c95de61d37931111e770a791d1c0a2e5663`,
  exact-byte SHA-256: `bb5adbcfcec5910fd56220b822db4c88c8dfaec713aef86c119e8741c849359b`.
  Proposed SKILL Git blob: `498726dc2f21fa54f5db3506740ea85e4fabc538`,
  exact-byte SHA-256: `45efc81cbfe0cb5a63945a74174fbed96c5bb3bfdf61e57125f4593328ef4176`
- [PR6](https://github.com/hsliuustc0106/hsliuustc0106-skills/pull/6)
  at `68d7b38df04c382e9e51c9fde28428181d3bc5a8` and
  [PR17](https://github.com/hsliuustc0106/hsliuustc0106-skills/pull/17)
  at `f01a5df38f337e65d80f420e6b22e0b30a5237af` remain open.
  This AFD-only supplement neither replaces their human edits nor imports their
  Omni checklist or maintenance workflow

## Historical observations at the 2026-10-06 pin

Read the actual target's compatibility pins, dependency metadata, CI commands,
markers, fixtures, and module status before applying these dated observations.
Do not port Omni pipeline, diffusion, or stage-payload contracts into AFD's
attention/FFN split, connector handshakes, role workers, or runner V1/V2 paths.

- E2E runner changes have a live owning contract:
  [e2e_testing.md](https://github.com/vllm-project/afd-plugin/blob/9cae2d2ddaae7e1752fc12ead577d59540b17f27/docs/design/module/e2e_testing.md).
  Route to that contract plus tests-quality evidence; add graph/DBO or platform
  overlays only for the scenario actually changed. Broad CODEOWNERS matching
  does not replace the module's more specific expertise
- [PR416](https://github.com/vllm-project/afd-plugin/pull/416) preserves caller
  chunked-prefill choices instead of automatically disabling the feature for
  DBO. Do not revive that removed default from old test advice
- Resolve accuracy gates from the frozen scenario, not the historical
  `GSM8K-7` shorthand in the performance reference. Current DeepSeek-V2-Lite
  DBO scenarios have a 24-sample floor; small-sample runs (up to 24) default
  to 0.25, larger runs and other models retain 0.27, and an explicit
  `AFD_GSM8K_THRESHOLD` takes precedence. At 24 samples this allows 6 correct
  answers rather than 7. This is smoke acceptance calibration, not proof of
  production accuracy, numerical equivalence, or paired validation on all backends
- [PR404](https://github.com/vllm-project/afd-plugin/pull/404) gates attention
  workspace warmup on graph-with-ubatching policy. Inspect worker-to-FFN
  workspace readiness when graph capture changes; ubatching alone does not
  justify extra eager warmup and synchronization
- Recent NPU changes need target-specific routing:
  [ubatch thread binding](https://github.com/vllm-project/afd-plugin/blob/9cae2d2ddaae7e1752fc12ead577d59540b17f27/afd_plugin/v1/worker/npu/ubatching.py#L37-L46)
  sets the device before stream queries/barriers;
  [layered W4A8 validation](https://github.com/vllm-project/afd-plugin/blob/9cae2d2ddaae7e1752fc12ead577d59540b17f27/docs/npu/TESTING.md#L24-L66)
  crosses feature flags, FFN dataflow, native bindings and kernels. Trace both
  ends rather than applying a CUDA-only graph check to these NPU paths
- [Routed native operators](https://github.com/vllm-project/afd-plugin/blob/9cae2d2ddaae7e1752fc12ead577d59540b17f27/docs/npu/CAM_ASYNC_ROUTED_OPS.md)
  tie HCCL buffer tiling and per-group allocations to source-built operator
  revisions. CPU goldens, Meta bindings, and dry runs do not establish device
  support. [Current Buildkite gates](https://github.com/vllm-project/afd-plugin/blob/9cae2d2ddaae7e1752fc12ead577d59540b17f27/.buildkite/cuda/test-ready.yml)
  select CPU-marked unit tests in a runtime-equipped image plus GPU E2E lanes;
  NPU evidence remains manual. Do not equate CPU selection with a dependency-free
  import requirement for every runtime module
- [PR421](https://github.com/vllm-project/afd-plugin/pull/421) remains open.
  Its GPU P2P colocation multi-pod deployment proposal is not landed architecture
  or a currently required Kubernetes E2E lane. Resolve its state anew before
  treating any proposed command or deployment contract as supported

## Calibration and limits

[Adjudicated cases](adjudicated-cases.json) contain two purposively selected
historical defect/fix pairs, four outcomes total. The fixed-clean cases mean
only that their specific defect is absent, not that the PR is approved or the
whole runtime is correct. Fixture checks are not reviewer precision, recall,
accuracy measurements, a blinded evaluation, or four independent samples.

PR416 covers caller-choice preservation and a reported Legacy startup stall;
it does not prove the separate large-message/SHM production deadlock is fixed.
PR404 covers the graph/eager warmup gate, with a public P2 review adjudication;
CPU/source evidence cannot establish GPU memory or synchronization performance.
The test fixtures parse only pinned excerpts without importing upstream code.

This is a partial public-source audit. GPU/NPU execution, model inference,
accuracy/performance, live distributed teardown and Kubernetes deployments were
not run. No live daily queue or delivery ledger was changed. The network-free
adapter trusts collector evidence; it does not itself prove remote pagination,
commit ancestry, or successful delivery. Missing evidence must remain unknown.

Validation for this pass: 30 network-free selector tests, three corpus
source/severity/routing/mechanism checks, and one AFD packaging test passed;
the full personal-repository suite passed 113 tests. An independent 19-test
selector pass included 1,000 seeded randomized cap/dedup scenarios. All 20 skill
entrypoints, local links, manifests, installation routing, shell syntax, Python
parsing and diff whitespace were checked. Eight full historical source files
matched Git blob and SHA-256 pins. The main/proposed canonical skill contains no
executable helpers, so source-helper execution is not applicable. These checks
validate this bounded supplement, not upstream GPU/NPU behavior.
