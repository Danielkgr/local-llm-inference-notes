# Historical coding client

[Investigation 16](../notes/16-the-approval-gate-that-blocked-its-own-linter.md)  /  [Current architecture](../CURRENT.md)

The [OpenCode example](opencode.sanitised.json) shows how five agents ended up sharing one slot and how an approval rule caught a linter.  The [instruction example](AGENTS.md) records the matching client guidance.

> [!WARNING]
> This is a historical example with permissive rules.  Do not install it as an access policy.  The provider addresses use reserved example domains.  The example omits live integrations, machine paths, and custom commands.

<br>

## Reading the configuration

| Setting | What to check |
|---|---|
| **Provider** | Count independent engine slots.  Two aliases can share the same queue. |
| **Rule order** | In the tested client, the last matching rule won.  A narrow tool exception followed the general approval rule.  Test both an allowed tool and a harmless denial. |
| **Read-only agents** | The tested version handled child permissions differently from the displayed configuration.  Verify the delegated session directly. |
| **Language tools** | The example uses executable names.  The path patterns illustrate ordering only.  They do not enforce filesystem isolation. |

For the later two-host design, see [worker routing](../notes/25-parallel-workers.md).
