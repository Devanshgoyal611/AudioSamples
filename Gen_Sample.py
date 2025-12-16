import edge_tts
import asyncio
import soundfile as sf
import numpy as np
import os

# Conversation: (voice, text)
conversation = [
    ("en-US-GuyNeural", "Thank you for contacting customer care. My name is Ryan. How can I help you today?"),
    ("en-US-JennyNeural", "Hi. One item is missing from my order."),
    ("en-US-GuyNeural", "I am sorry to hear that. May I have your order number, please?"),
    ("en-US-JennyNeural", "Yes, it is eight one two six four."),
    ("en-US-GuyNeural", "Thank you. Please allow me a moment to check the order details."),
    ("en-US-JennyNeural", "Okay."),
    ("en-US-GuyNeural", "I can see that your order included two items."),
    ("en-US-JennyNeural", "Yes, but only one was in the box."),
    ("en-US-GuyNeural", "Thank you for confirming. Which item was missing?"),
    ("en-US-JennyNeural", "The charger was not included."),
    ("en-US-GuyNeural", "I understand. Let me check whether it was shipped separately."),
    ("en-US-JennyNeural", "Alright."),
    ("en-US-GuyNeural", "I have checked, and it was not shipped separately."),
    ("en-US-JennyNeural", "So it was just missing?"),
    ("en-US-GuyNeural", "Yes, it appears to be missing from the package."),
    ("en-US-JennyNeural", "That is disappointing."),
    ("en-US-GuyNeural", "I apologize for the inconvenience."),
    ("en-US-JennyNeural", "What are my options now?"),
    ("en-US-GuyNeural", "We can resend the missing item or issue a refund."),
    ("en-US-JennyNeural", "If you resend it, how long will it take?"),
    ("en-US-GuyNeural", "The replacement should arrive within three to five business days."),
    ("en-US-JennyNeural", "Okay. I would like the replacement."),
    ("en-US-GuyNeural", "Certainly. I will arrange that for you."),
    ("en-US-JennyNeural", "Do I need to send any photos or proof?"),
    ("en-US-GuyNeural", "No, that will not be required in this case."),
    ("en-US-JennyNeural", "Alright, thank you."),
    ("en-US-GuyNeural", "You will receive a confirmation email shortly."),
    ("en-US-JennyNeural", "Okay."),
    ("en-US-GuyNeural", "Is there anything else I can assist you with today?"),
    ("en-US-JennyNeural", "No, that covers everything."),
    ("en-US-GuyNeural", "Thank you for your patience."),
    ("en-US-JennyNeural", "Goodbye.")
]


OUTPUT_SR = 24000       # Edge TTS default
PAUSE_SECONDS = 0.17    # Pause between speakers

async def generate_conversation():
    audio_segments = []
    pause = np.zeros(int(PAUSE_SECONDS * OUTPUT_SR))

    for idx, (voice, text) in enumerate(conversation):
        temp_file = f"_part_{idx}.wav"

        communicate = edge_tts.Communicate(text=text, voice=voice)
        await communicate.save(temp_file)

        audio, sr = sf.read(temp_file)
        audio_segments.append(audio)
        audio_segments.append(pause)

        os.remove(temp_file)

    final_audio = np.concatenate(audio_segments)
    sf.write("Audio22.wav", final_audio, OUTPUT_SR)

    print("✅ Combined conversation saved as two_person_conversation.wav")

asyncio.run(generate_conversation())
