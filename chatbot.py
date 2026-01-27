# PHI4-CHATBOT

import gradio as gr
import os
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import UserMessage
from azure.core.credentials import AzureKeyCredential

# Configurazione
endpoint = "https://models.github.ai/inference"
model_name = "microsoft/Phi-4"
with open("token.env", "r") as f:
    token = f.read().strip()

if not token:
    raise ValueError("Imposta GITHUB_TOKEN nel file .env")

client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
)

def rispondi(messaggio, storia):
    """Funzione di risposta del chatbot"""
    # Prepara messaggi conversazione
    messaggi_conversazione = []
    for msg in storia:
        messaggi_conversazione.append(UserMessage(msg))
    
    # Aggiungi messaggio corrente
    messaggi_conversazione.append(UserMessage(messaggio))
    
    # Ottieni risposta
    risposta = client.complete(
        messages=messaggi_conversazione,
        model=model_name,
        max_tokens=1000,
        temperature=1.0,
        top_p=1.0
    )
    
    return risposta.choices[0].message.content

# Crea interfaccia Gradio
app = gr.ChatInterface(
    fn=rispondi,
    title="Phi-4 Chatbot",
    description="Chat con il modello Phi-4 di Microsoft"
)

# Avvia l'applicazione
if __name__ == "__main__":
    app.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False  # Imposta True per ottenere URL pubblico
    )
