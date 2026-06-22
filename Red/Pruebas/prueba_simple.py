import cv2
import numpy as np
import tensorflow as tf

print("🔍 Cargando modelo...")
model = tf.keras.models.load_model('models/sign_language_model.h5')
letters = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

print("🎥 Iniciando cámara...")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Error: No se puede abrir la cámara")
    print("Verifica que la cámara esté conectada y no esté siendo usada por otra aplicación")
    exit()

print("\n✨ ¡Cámara funcionando! ✨")
print("📸 Instrucciones:")
print("   • Haz una seña con tu mano")
print("   • Presiona 'q' para salir")
print("   • La letra se detectará automáticamente cada segundo\n")

# Variables
last_prediction = ""
confidence_text = ""
frame_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Error al leer el frame de la cámara")
        break
    
    frame_count += 1
    
    # Detectar cada 30 frames (~1 segundo)
    if frame_count % 30 == 0:
        # Preprocesar
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.resize(gray, (128, 128))
        gray = gray.astype(np.float32) / 255.0
        gray = np.expand_dims(gray, axis=-1)
        gray = np.expand_dims(gray, axis=0)
        
        # Predecir
        predictions = model.predict(gray, verbose=0)
        predicted_class = np.argmax(predictions[0])
        confidence = np.max(predictions[0])
        letter = letters[predicted_class]
        
        last_prediction = letter
        confidence_text = f"Confianza: {confidence:.2%}"
        
        # Mostrar en consola
        print(f"🎯 Detectado: {letter} ({confidence:.2%})")
    
    # Mostrar información en el frame
    cv2.putText(frame, f"Letra: {last_prediction}", (10, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
    cv2.putText(frame, confidence_text, (10, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
    cv2.putText(frame, "Presiona 'q' para salir", (10, 150),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # Mostrar frame
    cv2.imshow("Traductor de Lenguaje de Senas", frame)
    
    # Salir con 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("\n👋 Programa terminado")
