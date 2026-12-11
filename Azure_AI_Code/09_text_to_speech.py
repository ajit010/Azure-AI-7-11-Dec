## Generate speech from text using Azure Cognitive Services Speech SDK

import os

from dotenv import load_dotenv
import azure.cognitiveservices.speech as speechsdk

load_dotenv()

config = speechsdk.SpeechConfig(
    subscription=os.environ["SPEECH_KEY"],
    region=os.environ["SPEECH_REGION"]
)

config.speech_synthesis_voice_name = (
    "en-US-JennyNeural"
)

config.set_speech_synthesis_output_format(
    speechsdk.SpeechSynthesisOutputFormat
    .Riff16Khz16BitMonoPcm
)

audio_config = speechsdk.audio.AudioOutputConfig(
    filename="support_message.wav"
)

synthesizer = speechsdk.SpeechSynthesizer(
    speech_config=config,
    audio_config=audio_config
)

text = (
    "The inventory application is unavailable. "
    "The technical team is investigating the issue."
)

result = synthesizer.speak_text_async(
    text
).get()

if result.reason == (
    speechsdk.ResultReason.SynthesizingAudioCompleted
):

    print("Audio generated: support_message.wav")

elif result.reason == speechsdk.ResultReason.Canceled:

    details = result.cancellation_details

    print("Canceled:", details.reason)
    print("Error:", details.error_details)

    raise RuntimeError("Speech synthesis failed")