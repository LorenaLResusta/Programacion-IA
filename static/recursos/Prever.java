import ai.onnxruntime.*;
import java.util.Map;

public class Prever {
    public static void main(String[] args) throws OrtException {
        OrtEnvironment entorno = OrtEnvironment.getEnvironment();
        try (OrtSession sesion = entorno.createSession("demanda.onnx", new OrtSession.SessionOptions())) {
            // hora, día, temperatura, viajes hace 1 h, ayer a esta hora, hace una semana
            float[][] fila = {{8f, 1f, 15.0f, 12f, 20f, 22f}};
            try (OnnxTensor x = OnnxTensor.createTensor(entorno, fila);
                 OrtSession.Result r = sesion.run(Map.of("X", x))) {
                float[][] y = (float[][]) r.get(0).getValue();
                System.out.printf("viajes previstos: %.1f%n", y[0][0]);
            }
        }
    }
}
