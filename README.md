# Phi-4 Chatbot

Questo progetto è un'interfaccia di chat basata su Gradio che utilizza il modello **Phi-4** di Microsoft tramite l'API Azure AI Inference.

---

## Requisiti

- Python 3.8+
- Conda (opzionale ma consigliato per la gestione dell'ambiente)
- Accesso a un token di autenticazione per il modello (GitHub token)

---

## Configurazione

### 1. Inserire il token

Per utilizzare il modello, è necessario fornire il proprio token di accesso.  
Crea un file chiamato `token.env` nella root del progetto e inserisci al suo interno il token in formato testo semplice, ad esempio:

```
ghp_XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

Il token verrà letto automaticamente all'avvio del programma.

---

### 2. Creare e attivare l'ambiente Conda

È presente un file `environment.yml` per creare l'ambiente con tutte le dipendenze necessarie.

Esegui i seguenti comandi:

```bash
conda env create -f environment.yml
conda activate phi4-chatbot
```

---

## Avvio dell'applicazione

Per avviare l'interfaccia Gradio esegui:

```bash
python nome_script.py
```

L'app sarà disponibile localmente su `http://127.0.0.1:7860`.  
Se vuoi ottenere un URL pubblico condivisibile, modifica il parametro `share=True` nella funzione `app.launch()`.

---

## Struttura del progetto

- `token.env`: file contenente il token di autenticazione (non incluso nel repository per motivi di sicurezza)
- `environment.yml`: definizione ambiente Conda con tutte le dipendenze
- `nome_script.py`: script principale che avvia il chatbot

---

## Note

- Assicurati di mantenere il token privato e non condividerlo pubblicamente.
- Il modello utilizza l’endpoint Azure AI Inference, quindi è richiesta una connessione internet attiva.
- Puoi personalizzare i parametri di chiamata al modello (es. `max_tokens`, `temperature`) direttamente nel codice.

---

Grazie per aver scelto questo progetto!  
Se hai domande o suggerimenti, sentiti libero di aprire una issue.

---
