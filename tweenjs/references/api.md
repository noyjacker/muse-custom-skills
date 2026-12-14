# TweenJS 1.0.2 inventory

Verified 2026-12-13 against CreateJS/TweenJS commit
`6df2b9ce7e68d3d824cc490b67cab2bc3204810a` (shallow clone; README,
package.json, src/ inventory read) and npm registry (tweenjs 1.0.2).

- Package `tweenjs`, main `lib/tweenjs.js`; builds `lib/tweenjs.js`,
  `tweenjs.min.js`, `tweenjs-NEXT(.min).js`.
- src/tweenjs: AbstractTween.js, Tween.js, Timeline.js, Ease.js,
  TweenGroup.js, plugins/, version.js. src/createjs: Ticker/Event
  support classes.
- Classes: Tween, Timeline, Ease (Penner, ratio signature).
- Docs: http://createjs.com/docs/tweenjs/ ; examples in repo.
- Upstream last push 2023-12-18 — stable/legacy, prefer animejs/
  shifty/motion for new projects.
