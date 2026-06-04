import pyttsx3

def crear_audio_reprogramacion():
    # 1. Inicializar el motor (El "Daemon" de voz)
    engine = pyttsx3.init()

    # 2. Configuración de parámetros (Tuning)
    # RATE: Velocidad de habla.
    # Para hipnosis/sugestión, mejor un poco lento (120-130).
    # Por defecto suele ser 200 (muy rápido).
    engine.setProperty('rate', 130)

    # VOLUME: De 0.0 a 1.0
    engine.setProperty('volume', 1.0)

    # 3. Selección de Voz (Buscando voz en español)
    # Esto itera sobre las voces instaladas en tu PC
    voices = engine.getProperty('voices')
    voice_found = False

    print("Buscando voces instaladas...")
    for voice in voices:
        # Imprimimos para que veas qué tienes instalado
        # print(f"- Detectada: {voice.name}")
        
        # Buscamos una que sea español (Sabina, Helena, Laura, etc.)
        if "spanish" in voice.name.lower() or "es-" in voice.id:
            engine.setProperty('voice', voice.id)
            print(f"✅ Voz en Español seleccionada: {voice.name}")
            voice_found = True
            break
    
    if not voice_found:
        print("⚠️ No encontré voz explícita en español, usaré la predeterminada del sistema.")

    # 4. El Payload (Tus comandos de reprogramación)
    # Basado en tu Sigilo: CONTROL, TRABAJO, RIQUEZA.
    # Usamos saltos de línea y pausas.
    frases = [
        "Soy disciplina y foco absoluto.",
        "Tengo el control total de mis impulsos.",
        "Disfruto escribiendo código en Python.",
        "Cada día soy más experto y valioso.",
        "Genero riqueza y seguridad para mi hija.",
        "Control. Trabajo. Riqueza.",
        "Hecho está."
    ]

    # Unimos las frases con pausas largas para que el cerebro procese
    # El truco: Repetir el ciclo varias veces en el mismo audio
    texto_final = "... ".join(frases) * 5  # Repite el bloque 5 veces

    # 5. Compilación (Guardar a archivo)
    nombre_archivo = "comando_nocturno_niko.mp3"
    print(f"Generando archivo de audio: {nombre_archivo}...")
    
    engine.save_to_file(texto_final, nombre_archivo)
    
    # 6. Ejecución del proceso
    engine.runAndWait()
    print("✅ Proceso terminado. El audio está listo en tu carpeta.")

if __name__ == "__main__":
    crear_audio_reprogramacion()