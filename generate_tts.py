import os
import azure.cognitiveservices.speech as speechsdk
import json
import subprocess

def get_azure_credentials():
    """Dynamically fetches the latest Azure Cognitive Services keys & region using Azure CLI.
    This ensures it works even when the sandbox resets."""
    
    print("Fetching Resource Group...")
    rg_cmd = ["az", "group", "list", "--query", "[0].name", "-o", "tsv"]
    rg_name = subprocess.check_output(rg_cmd).decode('utf-8').strip()
    
    if not rg_name:
        raise Exception("No Resource Group found. Please run 'az login' first.")
        
    print(f"Using Resource Group: {rg_name}")

    print("Fetching Region...")
    loc_cmd = ["az", "group", "show", "--name", rg_name, "--query", "location", "-o", "tsv"]
    location = subprocess.check_output(loc_cmd).decode('utf-8').strip()

    print("Fetching Cognitive Service Resource...")
    service_cmd = ["az", "cognitiveservices", "account", "list", "--resource-group", rg_name, "--query", "[0].name", "-o", "tsv"]
    service_name = subprocess.check_output(service_cmd).decode('utf-8').strip()

    if not service_name:
         raise Exception("No Speech Service found. Please run 'create_speech_service.sh' first.")

    print(f"Using Cognitive Service: {service_name}")

    print("Fetching API Key...")
    key_cmd = ["az", "cognitiveservices", "account", "keys", "list", "--name", service_name, "--resource-group", rg_name, "--query", "key1", "-o", "tsv"]
    api_key = subprocess.check_output(key_cmd).decode('utf-8').strip()
    
    return api_key, location

def generate_audio():
    # 1. Get credentials automatically!
    try:
        speech_key, speech_region = get_azure_credentials()
    except Exception as e:
        print(f"Error getting credentials: {e}")
        return

    # 2. Configure Speech SDK
    speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=speech_region)

    # Set the desired voice
    # Examples: 'hi-IN-SwaraNeural', 'hi-IN-MadhurNeural', 'en-IN-NeerjaNeural'
    speech_config.speech_synthesis_voice_name='hi-IN-SwaraNeural'

    # 3. Configure Output (save to file)
    output_filename = "output_hindi.wav"
    audio_config = speechsdk.audio.AudioOutputConfig(filename=output_filename)

    # 4. Create Synthesizer
    speech_synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config, audio_config=audio_config)

    # 5. Define the Text and SSML
    # SSML allows us to control the rate (speed), pitch, and other aspects of the voice
    text = "नमस्ते, यह एक परीक्षण है जिसमें टेक्स्ट को प्राकृतिक आवाज़ में बदला जा रहा है।"
    
    ssml_string = f"""
    <speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='hi-IN'>
        <voice name='hi-IN-SwaraNeural'>
            <prosody rate='0.90'>
                {text}
            </prosody>
        </voice>
    </speak>
    """

    print("\nGenerating audio using SSML with 90% prosody rate...")
    
    # 6. Synthesize!
    speech_synthesis_result = speech_synthesizer.speak_ssml_async(ssml_string).get()

    if speech_synthesis_result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        print(f"✅ Success! Audio saved to '{output_filename}'")
    elif speech_synthesis_result.reason == speechsdk.ResultReason.Canceled:
        cancellation_details = speech_synthesis_result.cancellation_details
        print(f"Speech synthesis canceled: {cancellation_details.reason}")
        if cancellation_details.reason == speechsdk.CancellationReason.Error:
            if cancellation_details.error_details:
                print(f"Error details: {cancellation_details.error_details}")

if __name__ == "__main__":
    generate_audio()
