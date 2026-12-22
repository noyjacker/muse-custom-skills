# Commander help, parsing, and runtime — detail

Help customisation, parsing configuration, and process behaviour behind
the short reference in
`~/workspace/custom-skills/flop_testnet_guide/node_modules/commander/Readme.md`
(vendored Commander 15.0.0; version, Node requirement, and upstream links
are stated there). Upstream docs not shipped in the package include
terminology, help-in-depth, options-in-depth, parsing-and-hooks, deprecated
features, and the release policy.

## Automated help

Help is generated from what Commander knows: name, description, arguments,
options with defaults/choices/env/preset annotations, and subcommands.
The default help option is `-h, --help`. If a command has subcommands, a
`help` command is added by default; `shell help spawn` and
`shell spawn --help` are equivalent. Long descriptions wrap to the
available width, unless a line-break followed by whitespace marks the
text as preformatted.

### Custom help text

```js
program.addHelpText('after', `

Example call:
  $ custom-help --help`);
```

Positions, in display order: `beforeAll` (global banner), `before`,
`after`, `afterAll` (global footer). The `All` positions apply to the
command and all its subcommands. The second parameter is a string or a
function returning one, called with `{ error, command }` — whether help
is shown due to a usage error, and the `Command` displaying it.

### Help after errors, suggestions

By default a usage error shows only a short message. Change that with
`program.showHelpAfterError()` for full help, or
`program.showHelpAfterError('(add --help for additional information)')`
for a custom line. Unknown commands/options get a spelling suggestion
(`Did you mean --help?`); disable with `program.showSuggestionAfterError(false)`.

### Help from code

- `.help()` — display help and exit immediately; `{ error: true }` writes
  to stderr and exits with an error status.
- `.outputHelp()` — output help without exiting; `{ error: true }` for stderr.
- `.helpInformation()` — return the built-in help as a string.

### Name, usage, description, summary

- `.name('pizza')` or `new Command('pm')` sets the name shown in help and
  used to locate executable subcommands. Without it Commander falls back
  to the script name from `.parse()` arguments, which varies with how the
  program is launched, so set it explicitly. Subcommands created for
  `.addCommand()` need their name set the same way.
- `.usage('[global options] command')` customises the first help line:
  `Usage: my-command [global options] command`.
- `.description(text)` is the help body; `.summary(text)` is the shorter
  text shown when the command is listed as a subcommand.

### Help option and help command

- `.helpOption('-e, --HELP', 'read more information')` changes the flags
  and description; `.helpOption(false)` disables the built-in help option.
  `.addHelpOption(option)` adds a self-constructed one.
- `.helpCommand(true|false)` turns the implicit help command on or off.
  `.helpCommand('assist [command]', 'show assistance')` renames it.
  `.addHelpCommand(command)` adds a self-constructed one.

### Help groups and formatting

Options and commands list under `Options:` and `Commands:` by default.
Create custom groups with `.optionsGroup(heading)` / `.commandsGroup(heading)`
while adding items, or `.helpGroup(heading)` on an individual `Option` or
`Command`. Formatting is done by the `Help` class: adjust data properties
and methods with `.configureHelp({...})`, or subclass via `.createHelp()`.
Useful properties include `sortSubcommands`, `sortOptions`,
`showGlobalOptions`; style methods such as `.styleTitle()` add colour.

### Custom event listeners

```js
program.on('option:verbose', function () {
  process.env.VERBOSE = this.opts().verbose;
});
```

`command` and `option` events allow custom actions when they are used.

## Parsing

### `.parse()` and `.parseAsync()`

No parameters parses `process.argv`, auto-detecting Electron and special
node options like `node --eval`. Or pass an array plus where user
arguments start:

- `'node'` (default): `argv[0]` is the app, `argv[1]` the script.
- `'electron'`: `argv[0]` is the app, `argv[1]` varies with packaging.
- `'user'`: the array is only user arguments.

```js
program.parse();
program.parse(process.argv);
program.parse(['--port', '80'], { from: 'user' });
```

Use `.parseAsync()` when any action handler or hook is `async`.

### Parsing configuration

- `.enablePositionalOptions()` — program options are recognised only
  before the subcommand, so a subcommand can reuse the same flag:
  `program -b subcommand` vs `program subcommand -b`.
- `.passThroughOptions()` — options are processed only before the
  command-arguments; the rest passes through untouched (no `--` needed),
  e.g. `program arg --port=80` passes `--port=80` as an argument. In a
  subcommand this requires positional options on the program.
- `.allowUnknownOption()` — unknown options become ordinary
  command-arguments and option scanning continues, mixing known and
  unknown options.
- `.allowExcessArguments()` — suppress the excess-arguments error.

### Legacy options as properties

Before Commander 7, option values were properties on the command, risking
clashes with `Command` members. `.storeOptionsAsProperties()` restores
that behaviour for unmodified legacy code; the action handler then
receives the command/options object with values as properties.

## TypeScript and factories

- `@commander-js/extra-typings` infers strong types for `.opts()` and
  `.action()` parameters from the definitions:
  `import { Command } from '@commander-js/extra-typings';`
- With `ts-node` and executable subcommands written as `.ts`, call through
  node so subcommands launch correctly: `node -r ts-node/register pm.ts`.
- `createCommand()` is an exported factory usable instead of `new Command()`:
  `import { createCommand } from 'commander'; const program = createCommand();`
  It is also a `Command` method, used internally by `.command()` to create
  subcommands; override it to customise the subcommand class.

## Running subcommands and node options

- `--harmony`: either `#! /usr/bin/env node --harmony` in subcommand
  scripts (not supported on Windows), or `node --harmony examples/pm publish`
  — the flag is preserved when spawning subcommand processes.
- Debugging executable subcommands: each runs as a child process. With
  `node --inspect` the inspector port increments by 1 for the spawned
  subcommand. In VSCode set `"autoAttachChildProcesses": true` in
  `launch.json`.
- npm run-script: npm consumes options before they reach the program.
  Pass `--` to stop npm's parsing: `npm run-script <command> [-- <args>]`.

## Errors, exit, and output

- `program.error('message')` invokes Commander's error handling for your
  own conditions; options set the exit code and `CommanderError` code, e.g.
  `program.error('Custom processing has failed', { exitCode: 2, code: 'my.custom.error' })`.
- By default Commander calls `process.exit()` on errors and after help or
  version display. `.exitOverride()` replaces that: the default override
  throws a `CommanderError` with `exitCode`, `code`, and `message`. A
  custom callback receives that error after the normal display and must
  terminate the program flow; if it returns, Commander calls
  `process.exit()`.

```js
program.exitOverride();
try {
  program.parse(process.argv);
} catch (err) {
  // custom processing
}
```

- `.configureOutput({ writeOut, writeErr, outputError })` redirects the
  stdout/stderr writes and error formatting, e.g. to colour errors red:

```js
program.configureOutput({
  writeOut: (str) => process.stdout.write(`[OUT] ${str}`),
  writeErr: (str) => process.stderr.write(`[ERR] ${str}`),
  outputError: (str, write) => write(`\x1b[31m${str}\x1b[0m`)
});
```

## Support

Enterprise support is offered through a Tidelift subscription; the Node
requirement, security-update window, and community forum are in the main
`Readme.md` under Support.
