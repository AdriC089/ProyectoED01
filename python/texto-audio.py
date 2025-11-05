import pyttsx3

# Inicializar el motor
engine = pyttsx3.init()

# Texto que quieres convertir a voz
text = "Hola a todos, esta es la unidad 2 de entornos de desarrollo"

rate = engine.getProperty('rate')  # Obtener la velocidad actual
engine.setProperty('rate', rate - 60)  # Reducir la velocidad de la voz

#Guardar el audio
wav_filename = "output.wav"
engine.save_to_file(text, wav_filename)

# Generar el audio y reproducirlo
engine.say(text)
engine.runAndWait()
