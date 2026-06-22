import cv2
from model import SignLanguageModel
import time

print("🔍 Cargando modelo...")
model = SignLanguageModel()
model.load_model('models/sign_language_model.h5')

print("🎥 Iniciando cámara...")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ No se pudo abrir la cámara")
    exit()

print("\n✨ Listo! Presiona:")
print("  ESPACIO - Detectar letra")
print("  ESC     - Salir")

last_prediction = ""
confidence_text = ""

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Mostrar instrucciones
    cv2.putText(frame, "Presiona ESPACIO para detectar", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    cv2.putText(frame, "ESC para salir", (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    
    # Mostrar última predicción
    if last_prediction:
        cv2.putText(frame, f"Letra: {last_prediction}", (10, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 0, 0), 3)
        cv2.putText(frame, confidence_text, (10, 140),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
    
    cv2.imshow("Traductor de Lenguaje de Senas", frame)
    
    key = cv2.waitKey(1)
    if key == 27:  # ESC
        break
    elif key == 32:  # ESPACIO
        # Detectar letra
        letter, confidence = model.predict(frame)
        last_prediction = letter
        confidence_text = f"Confianza: {confidence:.2%}"
        
        # Mostrar resultado en consola
        print(f"🎯 Letra detectada: {letter} (confianza: {confidence:.2%})")
        
        # Mostrar en frame
        cv2.putText(frame, f"Letra: {letter}", (10, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
        cv2.putText(frame, f"Confianza: {confidence:.2%}", (10, 140),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        cv2.imshow("Traductor de Lenguaje de Senas", frame)
        cv2.waitKey(500)  # Mostrar resultado medio segundo

cap.release()
cv2.destroyAllWindows()
print("\n👋 Programa terminado")
