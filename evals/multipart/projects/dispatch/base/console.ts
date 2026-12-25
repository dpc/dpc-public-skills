import { manifest, Parcel } from "./lib";

export const depot = "east";

/** Render today's pick list for the depot console. */
export function printList(parcels: readonly Parcel[]): string {
  return manifest(parcels).join(",");
}
