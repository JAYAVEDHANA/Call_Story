from df.enhance import enhance, init_df
import soundfile as sf


def reduce_noise(input_wav, output_wav):

    model, df_state, _ = init_df()

    audio, sr = sf.read(input_wav)

    enhanced = enhance(
        model,
        df_state,
        audio
    )

    sf.write(
        output_wav,
        enhanced,
        sr
    )

    return output_wav