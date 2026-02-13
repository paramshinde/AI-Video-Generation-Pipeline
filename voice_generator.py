import asyncio
import edge_tts

async def generate_voice(script, output_file="voice.mp3"):
    communicate = edge_tts.Communicate(
    script,
    voice="en-US-GuyNeural",
    rate="+15%"   # faster delivery
)

    await communicate.save(output_file)

def create_voice(script):
    asyncio.run(generate_voice(script))
