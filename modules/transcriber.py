import whisperx

def transcribe_audio(audio_path):

    model = whisperx.load_model(
        "medium",
        device="cpu",
        compute_type="int8",
        language="hi"
    )

    result = model.transcribe(
    audio_path,
    batch_size=4,
    task="translate"
)

    transcript = ""

    for segment in result["segments"]:
        transcript += segment["text"] + "\n"

    return transcript