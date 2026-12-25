# Spool

Each worker owns a queue. Dispatch can schedule several attempts with
the same ticket. Worker IDs are also numbers, so all public operations
on tickets must use `Ticket`, never raw integers.

Run `cargo test`. Test queue operations through the public API, checking
return values and the order of remaining jobs, including repeated tickets.
