---
name: callpath-outline
description: Use when explaining code paths, control flow, or code logic in a concise code-like format instead of prose or a call graph.
---

# Callpath Outline

A **callpath outline** shows selected calls along a code path in a readable, code-like form. The notation is informal and flexible, not executable or mechanically parsed.

Write calls as `[module::]function(arguments)`. A `:` expands a call into relevant nested calls:

```text
module::outer(arg):
    helper(arg)
    other::inner(value):
        leaf()
```

Follow these conventions only where they improve readability:

- Show relevant calls and preserve significant call order; omit other calls, arguments, and local computation without placeholders.
- Expand only calls whose internals matter. An unexpanded call has no `:`.
- Include enough module qualification and arguments to identify calls and show data flow.
- Normalize receiver syntax from `object.method(args)` to `method(object, args)`, adding `module::` when useful.
- Use `argument_name = value` to clarify how caller values map to parameters.
- Prefer source names. Explain transitions without a corresponding call as comments rather than invented calls.
- Use source-language comments when practical for conditions, elisions, and asynchronous, message, process, or other boundaries. Indentation means the selected path continues inside a call, not necessarily that its stack frame remains active.
- Show divergent paths under the call where they diverge and label their conditions with comments.

Example:

```text
rho::record_visualization(svg):
    visualization::run(args):
        stdin::read_to_end(limit = 4 MiB + 1)

        daemon::record(RecordVisualization {
            mime_type: SVG,
            content: svg,
        })

        // Across the daemon message boundary.
        serve_connection_io(first = message):
            handle_message(message):
                store::record(visualization_store, mime_type, content):
                    visualization_id(mime_type, content)
                    db::write(rho_db, id, visualization)

        daemon::recv(VisualizationRecorded { id })
        stdout::println(id)
```

Briefly introduce what the outline follows and any important omissions or assumptions. Add prose afterward only for facts the outline cannot express clearly.
