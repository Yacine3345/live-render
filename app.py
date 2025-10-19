import asyncio
from google import genai
import os

genai.configure(api_key=os.getenv("AIzaSyCVsShmi6Y3C7l0EvsDgX1x_0KLigIDSGE"))
client = genai.Client()
model = "gemini-2.5-flash-native-audio-preview-09-2025"
config = {
    "response_modalities": ["AUDIO"],
    "system_instruction": "Tu es un assistant vocal en français.",
}

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        print("Session Gemini Live démarrée sur Render")
        # Exemple avec fichier audio (remplacez par stream micro pour usage réel)
        with open("test.wav", "rb") as f:
            audio_data = f.read()
        await session.send_audio(audio_data, mime_type="audio/wav")
        async for response in session.responses:
            if response.payload and "audio" in response.payload:
                with open("output.wav", "wb") as f:
                    f.write(response.payload["audio"])
                print("Réponse audio générée : output.wav")
                break

if __name__ == "__main__":
    asyncio.run(main())