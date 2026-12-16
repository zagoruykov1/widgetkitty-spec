# Action catalog

A button or toggle references an ID under actions. A timer key, state field, HTTP source and action ID belong to separate namespaces. A tap runs a bounded rule. Values are read through templates, expressions and bindings. No implicit callback, arbitrary method, script or action chaining exists.

| Intent | Rule fragment | Result |
| --- | --- | --- |
| Add or replace | {"add":{"cups":1},"set":{"dirty":0}} | Both counters change on one accepted tap |
| Switch | {"toggle":"on"} | Binary state, maximum 1. Use a toggle or button |
| Cycle | {"cycle":"page"} | Wrap from maximum to zero |
| Pick or shuffle | {"random":"card"} or {"shuffle":["a","b"]} | Random state or bounded permutation |
| Count down | {"timer":{"key":"work","operation":"toggle","seconds":1800}} | [Timer operations and readings](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/time.md) |
| Track history | {"record":true} | Local journal with optional recordAmount. See [measured records](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/time.md) for weigh, undoWeigh and selectDay |
| Request new data | {"refresh":{"source":"temp"}} | [Connected HTTP source](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/docs/connections.md). Standalone rule |

Declare state fields with initial and maximum. Combine timer, record, set, add, cycle and random in a single object as needed. Each field has one writer. State toggle excludes other state mutations. Use requires with inclusive bounds to guard the whole local action. A rejected operation leaves local state unchanged. A message is optional feedback. The operations have no user-defined order. Up to 32 actions, 24 state fields and 8 timers.

Use destination on a link or button for an owner-configured Shortcut, website or phone number. This opens a local destination through the app and carries no credentials. Board gestures are internal to the selected board. Use [the registry](https://raw.githubusercontent.com/zagoruykov1/widgetkitty-spec/main/Schemas/capabilities.json) for available names. Its IDs describe editor operations. JSON uses field and operation, never a dotted action type.
