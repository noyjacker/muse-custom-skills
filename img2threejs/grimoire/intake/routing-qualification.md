# Routing Qualification Evidence

Detail for [`routing.md`](routing.md). Open when reporting what routing, a probe, or a
terminal mechanism has actually proven. Implemented mechanisms, narrow runtime
observations, and qualification are different things.

- **Real-image held-out quality remains unqualified.** `forge/benchmark_decisions.py`
  distinguishes `real` from `protocol-fixture` corpora. Fixture labels and
  caller-supplied authority attestations do not establish independent expert
  provenance or real-image quality.
- **Integrity is not native parity.** `route_artifact.py` checks D18 bytes/container
  structure and leaves runtime, visual quality, and rig parity unevaluated. Separate
  host-approved native terminal producers execute real geometry/capture checks;
  composed-scene/D12 acceptance remains separate.
- **Narrow observations are not release qualification.** A character live probe compared
  925 world-space vertex samples: maximum delta `1.21e-8 m`, below `9.97e-5 m`. Pixi's
  four authority probes and eight live replay probes passed with explicitly selected
  Playwright 1.64. These do not qualify arbitrary characters, arbitrary JavaScript,
  artwork quality, or a held-out corpus.
- **Live Jev routing is measured, not qualified.** A 44-case localization-v3 repair
  replay of 36 COCO images resolved 26/50 derived-owner targets and matched 46/60
  human boxes: 52% and 76.7%, below the 85%/80% promotion floors. All 44 temporary
  consents were revoked. This reuses previously evaluated images, not a newly unseen
  holdout; owner labels are request/category-derived, not expert labels. Native
  artifact delivery remains unproven.
- **Terminal mechanisms are conditional, not blanket blockers or blanket passes.**
  Required host approvals, independent producers, fresh replay, and authenticated
  semantic review are in [`routing-lifecycle-reference.md`](routing-lifecycle-reference.md).
  Scene and CS2 live verification is not claimed complete merely because those
  mechanisms exist.

Fixture tests prove the protocol and fail-closed paths, not real-image quality, live
provider behaviour, Blender export parity, or a deliverable. Test files by area are listed in
`routing.md` under "Where to check a claim".
