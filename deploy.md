# Azure Text-to-Speech (TTS) Automation

This project completely automates your 3-hour cycle when launching a new Azure AI Sandbox. Instead of clicking through the portal, use these three simple steps to orchestrate the generation of Hindi Text-to-Speech audio.

## Prerequisites
- The **Azure CLI** must be installed. (Run `brew install azure-cli` on Mac)
- **Python 3** and `pip` must be installed.
- Install the Azure Python SDK:
  ```bash
  pip3 install azure-cognitiveservices-speech
  ```

---

## Deployment Steps

Every time your Sandbox resets, run the following three commands in your terminal from this directory:

### Step 1: Login to Azure
```bash
az login
```
*This will open your browser. Log in using your KodeKloud/Sandbox credentials (e.g. `kk_lab_user_main-...@azurekmlprodkodekloud.onmicrosoft.com`)*.

### Step 2: Create the Speech Resource
```bash
./create_speech_service.sh
```
*This script will automatically:*
1. Detect your pre-provisioned Sandbox Resource Group
2. Identify the Region in use
3. Create a new "F0" or "S0" SpeechService Account
4. Print your API Key to the console for reference

### Step 3: Generate the Audio
```bash
python3 generate_tts.py
```
*This script bypasses the Speech Studio entirely. It will automatically:*
1. Query `az cli` for the newly created resource, location, and API Key
2. Hardcode the voice to `hi-IN-SwaraNeural` and load your sample Hindi text
3. Apply a 90% (`0.90`) prosody rate using SSML
4. Synthesize the audio and output a file named **`output_hindi.wav`** directly onto your laptop!

---

### Customizing the Audio (Optional)

If you want to use a different voice, language, or text, open `generate_tts.py` and modify the `ssml_string` variable.

```python
text = "Your new text here"
ssml_string = f"""
<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='hi-IN'>
    <voice name='hi-IN-SwaraNeural'>
        <prosody rate='0.90'>
            {text}
        </prosody>
    </voice>
</speak>
"""
```
