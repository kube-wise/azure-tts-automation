#!/bin/bash

# This script automates the creation of an Azure Speech Service (Text to Speech)
# It is designed to be easily run in Azure Cloud Shell or locally.

echo "Starting Azure Speech Service setup..."

# 1. In Azure AI Playground Sandboxes, we might not have permissions to CREATE a resource group, 
# but one is provided for us. Let's dynamically fetch it first!
RG_NAME=$(az group list --query "[0].name" -o tsv)

if [ -z "$RG_NAME" ]; then
    echo "Error: No Resource Group found. Please ensure you are logged into Azure (run 'az login')."
    exit 1
fi

echo "Detected Resource Group: $RG_NAME"

# 2. Get the location of the Resource Group
LOCATION=$(az group show --name "$RG_NAME" --query "location" -o tsv)
echo "Using Location: $LOCATION"

# 3. Generate a unique name for the Cognitive Service
SERVICE_NAME="speech-aditya-demo-$RANDOM"
echo "Creating Speech Service with name: $SERVICE_NAME..."

# 4. Create the Cognitive Services Account
# Kind: SpeechServices
# Sku: F0 (Free tier)
az cognitiveservices account create \
    --name "$SERVICE_NAME" \
    --resource-group "$RG_NAME" \
    --kind SpeechServices \
    --sku F0 \
    --location "$LOCATION" \
    --yes

if [ $? -ne 0 ]; then
    echo "F0 tier might not be available or limit reached. Trying S0 (Standard) tier..."
    az cognitiveservices account create \
        --name "$SERVICE_NAME" \
        --resource-group "$RG_NAME" \
        --kind SpeechServices \
        --sku S0 \
        --location "$LOCATION" \
        --yes

    if [ $? -ne 0 ]; then
        echo "Error: Failed to create the Speech Service."
        exit 1
    fi
fi

# 5. Retrieve the access keys
echo "Fetching access keys..."
KEY1=$(az cognitiveservices account keys list --name "$SERVICE_NAME" --resource-group "$RG_NAME" --query "key1" -o tsv)

# 6. Output the credentials
echo ""
echo "=================================================="
echo "✅ Setup Complete!"
echo "=================================================="
echo "Service Name : $SERVICE_NAME"
echo "Region       : $LOCATION"
echo "Resource Grp : $RG_NAME"
echo "API Key      : $KEY1"
echo "=================================================="
echo "🔗 Open Speech Studio: https://speech.microsoft.com/"
echo "=================================================="
