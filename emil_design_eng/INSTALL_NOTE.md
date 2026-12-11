# INSTALL_NOTE — emilkowalski/skills (20 skills)

- Installed at Noy's request on 2026-11-17 from https://github.com/emilkowalski/skills
- Upstream repo commit: 64eb3deb9a5fbfa041faf783e0bc3fd635872e9c (2026-11-15, "Add /ask-emil skill (#52)")
- License: MIT (repo root LICENSE, Copyright (c) 2026 Emil Kowalski)
- Contents: 20 skills, ALL pure Markdown text — 29 files total under skills/ (SKILL.md per skill
  plus RECIPES.md / API.md / CATALOG.md / AUDIT.md / PLAN-TEMPLATE.md / PICKER.md / STANDARDS.md
  where present). NO scripts, executables, binaries, JSON/YAML configs, hooks, or MCP definitions
  were installed; the upstream `npx skills@latest add` installer was NOT run.
- Skills: animate, animate-expo, animation-performance, animation-vocabulary, apple-design,
  ask-emil, ask-sonner, break-ui, choreograph, emil-design-eng, find-animation-opportunities,
  gestures, improve-animations, learn-taste, mobile-native, pick-ui-library, prototype,
  remove-animations, review-animations, write-swift
- Locations: ~/workspace/custom-skills/<name_underscores>/ and ~/.agents/skills/<name-hyphens>/
  for each skill. Installed copies are byte-identical to upstream (diff -r clean for all 20).
  This INSTALL_NOTE.md is a local addition in this folder only.
- Safety review (2026-11-17): CLEAN. No allowed-tools declarations, no credential/token/wallet/
  filesystem behaviour, no command execution, no prompt-injection or exfiltration patterns.
  URLs in the files are ordinary reference links to library/docs sites (Sonner, Vaul, easing.dev,
  Expo, etc.). Instructional mentions of `npx expo install …` appear only inside animate-expo
  guidance for a user's own Expo project — nothing was executed on install.
  5 skills carry `disable-model-invocation: true` (ask-emil, learn-taste, pick-ui-library,
  prototype, review-animations) — they only run when explicitly invoked.
  Several skills instruct an "Initial Response" canned greeting when invoked without a question;
  that is a presentation quirk, not a safety issue.
  Installation grants NO standing authorisation for any external action.
- SKILL.md sha256 (upstream = installed):
  animate 4ce49ea635ec175b45552bae070ea07b2d6aa5367047994250c1c095b71c8585
  animate-expo 67e5d2ebe23b3edf52ce9d399532f2ead2bd7eff127919dd1c3bbe489b04dd4d
  animation-performance 6481e7a611b54c0d1d229ac3ac516c05648e63aa79de88c0a1bdc5ae2666ab80
  animation-vocabulary 42df33f1583483cc441fcd76693b3399148602705d2e9b8a26665d6b1951cd0b
  apple-design 7fbacf928637e136da6d475358d0639667a3637ba772f03f8e815bb4c0b86946
  ask-emil b14d6fec27af1ce59e48c5444520c08abc3ae90e93e1843e19ca382512ac6233
  ask-sonner 4350ebfef0437875de80cc989059900b21ad621ea09f4709cc2917e7dee82d46
  break-ui fb126d176f3b6bf7dfe71f2ae6620ab3dd81e6282c672a1801720055addfce18
  choreograph 0a6802bb2fd5a3993842d48332b8ab56ae5bab369ffa8700f85f6fcff56b8478
  emil-design-eng cdbfe467e6c9a4940c3a19e795cecf1ba659378d7412e06c245c6ae49da47da6
  find-animation-opportunities 331479e0d867f90d637ef3ef1bdbbd38498d144ab493442afdfbc138abc751b4
  gestures 1928c86cce924a2a178ddd156ba5ed0f184665a1f95b549724ffb5ae703e994f
  improve-animations 632be90e04261192112571b05abd5708fbb846808a4a7780717ee206daa6c6f6
  learn-taste d624b8cd475eec24c5dc3f49b0380b56c8dab8399df11b92d7c9685aa8d4d33e
  mobile-native 705e267bc47ea61e4c6f94d121efeebdb994055f482673b8a72f4a0dd62f1968
  pick-ui-library db10dc6b2a0c340d873f69e35140ceb3c929e15664b33fcacd1ecb25c5574df3
  prototype 30def86c5a5a0794a954b2a046d24c847c7129f316d79892abff73d54d79adc0
  remove-animations 228d98a3d05637f2ff8fc2d1c2bd88c14783c8c901105cac39a7ae24a4d3e408
  review-animations 9ceb5072ce5d5e51b07efa60817c66d06fc6492b7900b44dff5ff0f8f7bcf188
  write-swift ad8f3af70b627c165ecd73ecdba49449e35301dd845c397cf813f06582bbdac2
