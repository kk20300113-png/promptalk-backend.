import google.generativeai as genai
import os
import logging
import json
import asyncio

logger = logging.getLogger(__name__)

async def generate_transcription_stream(audio_bytes, filename):
    """
    Generates transcription for audio using Gemini, yielding SSE events.
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        yield f"event: error\ndata: {json.dumps({'error': 'GOOGLE_API_KEY is not set'}, ensure_ascii=False)}\n\n"
        return

    genai.configure(api_key=api_key)
    
    # Use the model requesting by user or default to a capable flash model
    # User asked for 'gemini 3 flash', which is 'gemini-3-flash-preview'
    model_name = "gemini-3-flash-preview" 

    try:
        model = genai.GenerativeModel(model_name)
        
        # Prepare the prompt
        prompt = "Transcribe the following audio file. Output ONLY the transcription text, no preamble."
        
        # Gemini expects parts. For audio, we can pass the bytes with mime type.
        # Assuming typical audio formats.
        mime_type = "audio/mp3" # Default
        if filename.lower().endswith(".wav"):
            mime_type = "audio/wav"
        elif filename.lower().endswith(".m4a"):
            mime_type = "audio/mp4" # m4a is typically mp4 container
        elif filename.lower().endswith(".mp3"):
            mime_type = "audio/mp3"
        elif filename.lower().endswith(".ogg"):
            mime_type = "audio/ogg"

        # Generate content (streaming)
        logger.info(f"Sending audio ({len(audio_bytes)} bytes, {mime_type}) to {model_name}...")
        
        response = await model.generate_content_async(
            [prompt, {"mime_type": mime_type, "data": audio_bytes}],
            stream=True
        )
        
        async for chunk in response:
            if chunk.text:
                data = json.dumps({"text_chunk": chunk.text}, ensure_ascii=False)
                yield f"data: {data}\n\n"
                
    except Exception as e:
        logger.error(f"Gemini transcription error: {e}")
        error_msg = str(e)
        if "404" in error_msg:
             error_msg += f" (Model {model_name} might not be available to your key/region)"
        yield f"event: error\ndata: {json.dumps({'error': error_msg}, ensure_ascii=False)}\n\n"
