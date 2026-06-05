from pydub import AudioSegment
from pydub.effects import normalize


def preprocess_audio(
        input_file,
        output_file
):

    audio = AudioSegment.from_file(
        input_file
    )

    # Convert to mono
    audio = audio.set_channels(1)

    # Convert to 16kHz
    audio = audio.set_frame_rate(
        16000
    )

    # Normalize volume
    audio = normalize(audio)

    audio.export(
        output_file,
        format="wav"
    )

    return output_file