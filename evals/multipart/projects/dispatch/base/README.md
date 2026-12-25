# Dispatch

`lib.ts` ships alone to several warehouses. Keep it independent of our
local console. Parcel IDs are nonempty alphanumeric strings. Zones are
case-sensitive. The console currently prints every parcel.

Use TypeScript 5 and Node 22. Run `tsc && node build/test.js`.
Cover the public library and rendered lists with example shipments.
