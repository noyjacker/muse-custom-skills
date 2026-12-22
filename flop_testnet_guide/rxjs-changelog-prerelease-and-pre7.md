# RxJS changelog history — 7.0 prereleases and pre-7 milestones

Detail file for the vendored `node_modules/rxjs/CHANGELOG.md` (installed
7.8.2). Open this when a behaviour looks like a 7.0 breaking change, or when
reading code written against RxJS 5/6. It keeps the breaking semantics that
still define the 7.8.2 API and the pre-7 milestones that explain its shape.
Per-release bug-fix entries for the 7.0.0 alpha/beta/rc line (2019-09-18 to
2021-04-28), all of 6.x (2018-01-12 to 2019-09-03), and all of 5.x
(2015-09-02 to 2017-12-21) are not kept: they are superseded by 7.8.2,
several prerelease entries repeat each other verbatim, and the full text is
recoverable from the upstream repository (github.com/reactivex/rxjs) or by
reinstalling the package, which regenerates `node_modules` anyway. Stable
7.x entries are verbatim in `rxjs-changelog-7x-stable.md` beside this file.

## 7.0 prerelease breaking semantics still in force

- **Notifiers must emit, not complete.** For `audit`, `bufferToggle`,
  `bufferWhen`, `debounce`, `delayWhen`, `sample`, `throttle`, and
  `windowToggle`, a duration/notifier/closing selector that merely completes
  does nothing; it must send a `next` notification (7.0.0-beta.9).
- **Final buffered/windowed values are emitted.** `buffer` always emits its
  remaining buffer when the source closes, and its `closingNotifier`
  completing no longer completes the result; `window`'s boundaries likewise
  no longer complete the result, and the final window stays open until the
  source completes. Old behaviour needs `endWith` + `skipLast(1)`
  (7.0.0-beta.11).
- **Renames for consistency:** `exhaust` → `exhaustAll`,
  `combineLatest` operator → `combineLatestAll` / `combineLatestWith`,
  `zip` operator → `zipWith`, `race` operator → `raceWith`, plus
  `concatWith` and `switchScan` added (7.0.0-beta.0 to beta.11, alpha.1).
- **`connectable` takes a config object**, not a bare `Subject`
  (7.0.0-rc.3); `connect` operator and a fully configurable `share`
  (with `SubjectLike`) were added in beta.10. `Observer` has no optional
  `closed`; `Subscribable` only supports a valid `[Symbol.observable]()`
  return.
- **Promise/interop:** `firstValueFrom` / `lastValueFrom` added (beta.0),
  later gaining an optional `defaultValue` (rc.0); first-class
  `AsyncIterable` and `ReadableStream` conversion, e.g.
  `from(readableStream)` (beta.0, beta.14). Experimental `for await` on
  `Observable` was removed (beta.1).
- **Defaults and argument checks:** `defaultIfEmpty` requires an argument
  and no longer converts `undefined` to `null`; `defaultIfEmpty`,
  `elementAt`, `first`, and `last` accept an explicit `undefined` default
  (beta.13). `iif` rejects `undefined` result arguments — use `EMPTY`
  (beta.9). `defer` factories must return an `ObservableInput`, not
  `void`/`undefined` (beta.1). `single` throws when nothing matches;
  `take`/`takeLast` throw `TypeError` at runtime for negative, `NaN`, or
  missing counts (beta.1). `skipLast(0)` or less mirrors the source
  (beta.6).
- **`throwError` takes a factory** (beta.5): to emit a function as the
  error, wrap it — `throwError(() => fn)`.
- **`Subscription.add` returns nothing** and `remove` removes any teardown
  by reference (beta.5); this reverses the 5.0 behaviour where `add`
  returned a `Subscription`.
- **Error handling config:** `config.onUnhandledError` (beta.6) — errors
  during subscription setup after error/complete throw in their own stack
  unless reconfigured to `console.warn`. The `this`-context
  `unsubscribe` in observer functions is gone unless
  `config.useDeprecatedNextContext = true` (beta.5, performance penalty).
  `map`'s `thisArg` defaults to `undefined` (beta.6).
- **`ajax`:** body serialization follows XHR defaults — `Blob`,
  `ArrayBuffer`/views, `FormData`, `URLSearchParams`, `string`, and
  `ReadableStream` pass through; other objects are `JSON.stringify`-ed
  with `Content-Type: application/json;charset=utf-8`; a configured
  `Content-Type` no longer affects serialization. Use `AjaxConfig`, not
  `AjaxRequest`, for `progressSubscriber`/`createXHR` (beta.5).
  `responseType` defaults to `"json"` again (beta.12); forced abort
  errors (beta.11); `params` query-string option and streaming progress
  added (beta.14, beta.11); custom XSRF cookie/header support (beta.8);
  IE10 and lower dropped (beta.4).
- **`zip` treats iterables as push streams**, not pull-as-needed: an
  endless iterable locks the thread; compose with `map` instead (beta.5).
  `zip` also accepts an array of sources (beta.8), and `combineLatest`
  accepts a dictionary of sources (beta.4).
- **Operator authoring:** `lift` is not exposed in the TypeScript types
  and is deprecated — write operators as functions returning
  `new Observable(...)` (beta.3/beta.4). `new Subscriber` no longer takes
  0–3 arguments; both it and `Subscriber.create` are deprecated (beta.7).
- **Miscellaneous:** `count`'s predicate no longer receives the source
  (beta.8); `pairs` is deprecated for `from(Object.entries(obj))` and
  needs an `Object.entries` polyfill on IE (beta.8); `ReplaySubject` no
  longer schedules emissions — compose `observeOn` (beta.1); `timestamp`
  takes a `TimestampProvider` (`{ now() }`) (beta.1); `race()` does not
  subscribe to later sources after a synchronous complete/error
  (alpha.0); `rxjs/Rx` and `rxjs-compat` are gone, and RxJS 7 requires
  TypeScript 3.5+ at minimum (alpha.0). `Symbol.observable` compatibility
  needs `@types/node` 14.14.3+ and `symbol-observable` 3.0.0+ (beta.9);
  the `unique symbol` typing added there was reverted in rc.0.
  `animationFrames` was added in alpha.0.

## Pre-7 milestones that explain the current shape

- **5.5.0 (2017-10-18): lettable (pipeable) operators and `pipe()`** —
  the higher-order operator functions (`map`, `filter`, `switchMap`, …)
  used today, replacing prototype patching. `shareReplay` itself arrived
  in 5.4.0 (2017-05-09) with `skipLast`; its config object and `refCount`
  option arrived in 6.4.0 (2019-01-30).
- **6.0.0 (2018-04-24): import and naming overhaul.** Pipeable operators
  moved to `rxjs/operators` (superseded by top-level `rxjs` imports in
  7.2.0); creation functions and types import from `rxjs`, `ajax` from
  `rxjs/ajax`, `webSocket` from `rxjs/webSocket` (JSON serializer by
  default since 6.0.0-beta.4). Result selectors were removed from
  `mergeMap`/`concatMap`/`switchMap`/`exhaustMap`/`first`/`last`/
  `bindCallback`/`bindNodeCallback`/`fromEvent`/`fromEventPattern` —
  compose with `map`. `never` became the `NEVER` constant, `_throw`
  became `throwError`, `if` became `iif`, scheduler names gained the
  `Scheduler` suffix (`asapScheduler`, …), and `Symbol.iterator` /
  `Symbol.observable` stopped being polyfilled. Operator versions of
  `merge`/`concat`/`zip`/`race`/`onErrorResumeNext` were removed in
  favour of the static functions — the `*With`/`*All` operator names
  above are their 7.0 successors. `throwIfEmpty` and
  `TestScheduler.run()` (with time-progression syntax) also date from
  the 6.0 line.
- **6.1.0–6.5.3 (2018-05-03 to 2019-09-03):** `isObservable` (6.1.0),
  `endWith` (6.2.0), `fromFetch` from `rxjs/fetch`, dictionary arguments
  for `forkJoin`/`combineLatest`, `partition` as a creation function, and
  `scheduled` replacing scheduler arguments on creation functions
  (all 6.5.0). `ajax`'s `crossDomain` opt-in from 6.0 was deprecated in
  7.5.2 — the newer entry wins.
- **5.0.0 (2016-12-13):** `timeout` always throws `TimeoutError` (no
  `errorToSend` argument, rc.5). Renames along the 5.x line
  (`switchFirst` → `exhaust` in 5.0.0-alpha.14; `do` → `tap`,
  `finally` → `finalize`, `catch` → `catchError` as lettable operators
  in 5.5.0-beta.0) are the names still used in 7.8.2.
