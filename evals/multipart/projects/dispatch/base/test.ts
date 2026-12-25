import { manifest } from "./lib";
import { printList } from "./console";

const parcels = [{ id: "a", zone: "west" }, { id: "b", zone: "east" }];

if (manifest(parcels).join(",") !== "a,b") throw Error("dispatch order");
if (printList(parcels) !== "a,b") throw Error("pick list");
