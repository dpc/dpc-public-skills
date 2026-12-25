export interface Parcel {
  readonly id: string;
  readonly zone: string;
}

/** List all parcel IDs in dispatch order. */
export function manifest(parcels: readonly Parcel[]): string[] {
  return parcels.map(parcel => parcel.id);
}
