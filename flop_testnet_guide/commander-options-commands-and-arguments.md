# Commander options, commands, and arguments — detail

Worked examples and edge cases behind the short reference in
`~/workspace/custom-skills/flop_testnet_guide/node_modules/commander/Readme.md`
(vendored Commander 15.0.0; version, Node requirement, and upstream links
are stated there).

## Option types in full

Boolean and value options are `undefined` unless set on the command line
or given a default. Value options are greedy: `--id -xyz` reads `-xyz` as
the value. A missing value errors:
`error: option '-p, --pizza-type <type>' argument missing`.

```js
program
  .option('-d, --debug', 'output extra debugging')
  .option('-s, --small', 'small pizza size')
  .option('-p, --pizza-type <type>', 'flavour of pizza')
  .option('-c, --cheese <type>', 'add the specified type of cheese', 'blue');
program.parse(process.argv);
const options = program.opts(); // { debug, small, pizzaType, cheese }
```

Boolean shorts combine, optionally ending in one value-taking short:
`-d -s -p cheese` = `-dsp cheese`. `--` ends option processing; anything
after it is taken literally. Options are not positional by default and may
appear before or after arguments. Multi-word long names camelCase:
`--template-engine` -> `opts().templateEngine`.

### Negatable boolean and boolean-or-value

```js
program
  .option('--no-sauce', 'Remove sauce')          // sauce defaults true; --no-sauce -> false
  .option('--cheese <flavour>', 'cheese flavour', 'mozzarella')
  .option('--no-cheese', 'plain with no cheese') // --no-cheese -> cheese === false
  .option('-t, --topping [type]', 'optional topping');
```

- `--no-x` defined alone (no positive `--x`) also makes `x` default `true`.
  There is no implicit `--sauce`; using it errors as unknown.
- Optional-value `[type]`: absent -> `undefined`, bare `--topping` -> `true`,
  `--topping mushroom` -> `'mushroom'`.
- Optional-value options are not greedy and ignore dash-prefixed arguments
  (`--id -ABCD` leaves `id` boolean `true`); force one with `--id=-ABCD`.
  Negative numbers are accepted as the value.

### Required and variadic options

```js
program
  .requiredOption('-c, --cheese <type>', 'pizza must have cheese')
  .option('-n, --number <numbers...>', 'specify numbers')
  .option('-l, --letter [letters...]', 'specify letters');
```

- `requiredOption()` must have a value after parsing — from the command
  line, a default, or the environment — else
  `error: required option '-c, --cheese <type>' not specified`.
  Otherwise it takes the same parameters as `.option()`.
- Variadic (`...` after the placeholder) collects an array, reading until
  the first dash-prefixed argument; `--` stops option processing entirely.
  A value in the same argument (`--letter=A`, `-n80`) means no further
  values are read, so following words stay operands.
  `collect -n 1 2 3 --letter a b c` -> `{ number: ['1','2','3'], letter: ['a','b','c'] }`.

### Explicit `Option` configuration

For less common cases construct an `Option` and pass it to `.addOption()`:

```js
import { Option } from 'commander';
program
  .addOption(new Option('-s, --secret').hideHelp())
  .addOption(new Option('-t, --timeout <delay>', 'timeout in seconds').default(60, 'one minute'))
  .addOption(new Option('-d, --drink <size>', 'drink size').choices(['small', 'medium', 'large']))
  .addOption(new Option('-p, --port <number>', 'port number').env('PORT'))
  .addOption(new Option('--donate [amount]', 'optional donation in dollars').preset('20').argParser(parseFloat))
  .addOption(new Option('--disable-server', 'disables the server').conflicts('port'))
  .addOption(new Option('--free-drink', 'small drink included free').implies({ drink: 'small' }));
```

- `choices()` rejects other values with an error listing the allowed set.
- `env('PORT')` takes the value from the environment; help shows `(env: PORT)`.
- `preset()` is the value used when an optional-value option is given bare.
- `conflicts()` errors if both options are used; `implies()` sets other
  option values when this one is present.
- `.makeOptionMandatory()` on an `Option` matches `.requiredOption()`.

### Custom option processing

The callback receives `(value, previous)` and returns the new value. Throw
the exported `InvalidArgumentError` for bad input. An optional starting
value follows the function.

```js
import { InvalidArgumentError } from 'commander';
function myParseInt(value) {
  const parsed = parseInt(value, 10);
  if (isNaN(parsed)) throw new InvalidArgumentError('Not a number.');
  return parsed;
}
program
  .option('-f, --float <number>', 'float argument', parseFloat)
  .option('-i, --integer <number>', 'integer argument', myParseInt)
  .option('-v, --verbose', 'verbosity that can be increased', (v, prev) => prev + 1, 0)
  .option('-c, --collect <value>', 'repeatable value', (v, prev) => prev.concat([v]), [])
  .option('-l, --list <items>', 'comma separated list', (v) => v.split(','));
```

### Reading option values

- `.opts()` — this command's parsed options.
- `.optsWithGlobals()` — local values merged with global (parent) values.
- `.getOptionValue(name)` / `.setOptionValue(name, value)` — one option.
- `.getOptionValueSource(name)` / `.setOptionValueWithSource(...)` — also
  track where the value came from (command line, env, default, ...).

## Commands in full

Three ways to add a subcommand; note what each returns:

```js
// Action handler: description set separately. Returns the new command.
program.command('clone <source> [destination]')
  .description('clone a repository into a newly created directory')
  .action((source, destination) => { /* ... */ });

// Stand-alone executable: description as second parameter. Returns `this`.
program
  .command('start <service>', 'start named service')
  .command('stop [service]', 'stop named service, or all if no name supplied');

// Prepared separately. Returns `this`.
program.addCommand(build.makeBuildCommand());
```

- Subcommands may be nested.
- Config passed to `.command()`/`.addCommand()`: `{ hidden: true }` removes
  the command from help; `{ isDefault: true }` runs it when no subcommand is
  given; `{ executableFile: 'name' }` customises the executable file.
- `.alias('name')` adds an alternative command name.
- `.command()` copies inherited settings from the parent at creation time
  only — later parent changes are not inherited. `.addCommand()` does not
  copy them; call `.copyInheritedSettings()` on the subcommand if wanted.

### Command-arguments

Declare them in the `.command()` string (the only way for executable
subcommands) or one by one with `.argument()`, which allows a description
and a default for optional arguments:

```js
program
  .argument('<username>', 'user to login')
  .argument('[password]', 'password for user, if required', 'no password given')
  .action((username, password) => { /* ... */ });
```

- Only the last argument may be variadic (`<dirs...>`); it arrives as an
  array.
- `.arguments('<username> <password>')` adds several at once, without
  descriptions.
- Explicit `Argument` objects add `choices()` and `default(value, description)`:

```js
import { Argument } from 'commander';
program
  .addArgument(new Argument('<drink-size>', 'drink cup size').choices(['small', 'medium', 'large']))
  .addArgument(new Argument('[timeout]', 'timeout in seconds').default(60, 'one minute'));
```

- Custom argument processing mirrors options: `.argument('<first>', 'integer argument', myParseInt)`
  with an optional starting default after the function. Processed values go
  to the action handler and are saved as `.processedArgs`.

### Action handler

Parameters are the declared arguments in order, then the parsed options,
then the command object:

```js
program
  .argument('<name>')
  .option('-t, --title <honorific>', 'title to use before name')
  .action((name, options, command) => { /* ... */ });
```

With a function expression (not an arrow function), `this` is the running
command, so `this.args[0]` and `this.opts()` work without parameters.
An `async` handler requires `.parseAsync()` instead of `.parse()`.

When a command runs, its options and arguments are validated: unknown
options, missing arguments, and excess arguments are errors.
`.allowUnknownOption()` and `.allowExcessArguments()` suppress those checks.

### Stand-alone executable subcommands

Passing a description to `.command()` selects executable subcommands.
Commander looks beside the entry script for `command-subcommand`
(e.g. `pm-install`, `pm-search`), trying common extensions such as `.js`.
`executableFile` in the config sets a custom name/path; `.executableDir()`
sets a custom search directory. Options for an executable subcommand are
handled inside the executable, not declared at the top level. For a
globally installed program the executables need mode `755`.

### Life cycle hooks

```js
program.hook('preAction', (thisCommand, actionCommand) => { /* ... */ });
```

| event | when | parameters |
| :-- | :-- | :-- |
| `preAction`, `postAction` | before/after the action handler for this command and nested subcommands | `(thisCommand, actionCommand)` |
| `preSubcommand` | before parsing a direct subcommand | `(thisCommand, subcommand)` |

Hooks may be `async` (then use `.parseAsync()`); several hooks per event
are allowed.
