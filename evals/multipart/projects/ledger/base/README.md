# Ledger

Our billing team reads orders from a local JSON lines file. Each record has
an integer `id`, a customer name (`customer`) and an optional `state`.
Absent state means open. Both billing and the web preview use `read_orders`.
The console also calls `preview` directly on imported lists.

Use `python -m unittest`. Exercise the public functions with real files or
streams and check consumer-visible records, including edge cases.
