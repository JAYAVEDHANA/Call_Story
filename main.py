from modules.transcriber import transcribe_audio

transcript = transcribe_audio(
    "temp_audio/test.wav"
)

print("\nTRANSCRIPT:\n")
print(transcript)