# Se utilizzate la piattaforma colab, lanciate il comando "!pip install azure-ai-inference" per installare l'API
# Ricordatevi di creare il file token.env con un token valido, e di caricarlo sulla VM di colab

from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import UserMessage
from azure.core.credentials import AzureKeyCredential

# Configurazione
endpoint = "https://models.github.ai/inference"
model_name = "microsoft/Phi-4"
with open("token.env", "r") as f:
    token = f.read().strip()

client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
)

def classifica_semplice(testo):
    """Classifica un ticket in modo semplice"""
    prompt = f"Classifica: '{testo}' in: rete, software, hardware o generale. Rispondi con una sola parola."
    
    risposta = client.complete(
        messages=[UserMessage(prompt)],
        model=model_name,
        max_tokens=20,
        temperature=0.1
    )
    
    return risposta.choices[0].message.content.strip()

# Test
ticket = "Il server non risponde alle richieste di rete"
categoria = classifica_semplice(ticket)
print(f"Ticket: {ticket}")
print(f"Categoria: {categoria}")
