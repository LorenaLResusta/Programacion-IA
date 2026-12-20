import { readFileSync } from "node:fs";
const t = performance.now();
const lineas = readFileSync("datos/viajes.csv", "utf8").trim().split("\n").slice(1);
const horas = new Array(24).fill(0);
for (const l of lineas) horas[Number(l.split(",")[5].slice(11, 13))]++;
console.log(JSON.stringify(horas));
console.log(`${Math.round(performance.now() - t)} ms`);
