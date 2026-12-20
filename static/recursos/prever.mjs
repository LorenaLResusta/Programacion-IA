import * as ort from "onnxruntime-node";
const sesion = await ort.InferenceSession.create("demanda.onnx");
// hora, día, temperatura, viajes hace 1 h, ayer a esta hora, hace una semana
const fila = Float32Array.from([8, 1, 15.0, 12, 20, 22]);
const salida = await sesion.run({ X: new ort.Tensor("float32", fila, [1, 6]) });
console.log("viajes previstos:", salida[sesion.outputNames[0]].data[0].toFixed(1));
