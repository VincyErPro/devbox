# 🧰 Developer Toolbox

**Utility desktop moderna per chi scrive codice.**

Un'unica applicazione con gli strumenti che usi ogni giorno mentre sviluppi: validatore JSON, tester regex, encode/decode URL e Base64, generatore hash, UUID, convertitore timestamp, decodificatore JWT e convertitore colore.

> Costruita con **Python + PySide6**, interfaccia dark theme, leggera e reattiva.

---

## ✨ Caratteristiche

| Strumento | Cosa fa |
|-----------|---------|
| 📋 **JSON** | Valida e formatta JSON con indentazione |
| 🔍 **Regex** | Testa espressioni regolari in tempo reale |
| 🔗 **URL / Base64** | Encode e decode URL e Base64 |
| 🔐 **Hash** | MD5, SHA-1, SHA-256, SHA-512, SHA3-256, BLAKE2 |
| 🆔 **UUID** | Genera identificativi UUID |
| ⏱️ **Timestamp** | Converte data ↔ timestamp Unix |
| 🎫 **JWT** | Decodifica header e payload di token JWT *(solo decodifica, non verifica la firma)* |
| 🎨 **Colore** | Converte HEX ↔ RGB ↔ HSL con anteprima visiva |

Ogni output ha un pulsante **Copia** per incollare subito il risultato nel tuo editor.

---

## 🚀 Avvio rapido

### Prerequisiti

Python 3.11+ e PySide6.

```bash
# Clona la repository
git clone https://github.com/VincyErPro/devbox.git
cd devbox

# Installa le dipendenze
pip install -r requirements.txt

# Avvia l'applicazione
python main.py
```

Oppure, se preferisci un ambiente virtuale:

```bash
python -m venv .venv
source .venv/bin/activate   # su Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

---

## 🎨 Interfaccia

- **Dark theme** moderno con palette coerente (blu accento, sfondi profondi)
- **Sidebar** con icone per navigare tra gli strumenti
- **Carte con ombra** e bordi arrotondati per ogni pagina
- **Font monospaced** per input e output tecnici
- **Responsivo**: si adatta al ridimensionamento della finestra

---

## 📦 Struttura del progetto

```
devbox/
├── main.py              # Finestra principale e navigazione
├── styles.py            # Palette colori e stili condivisi
├── pyproject.toml       # Configurazione progetto e dipendenze
├── requirements.txt     # Dipendenze Python
├── README.md            # Questo file
└── tools/               # Ogni strumento è un modulo separato
    ├── base.py          # Classe base per tutti i tool
    ├── json_tool.py     # Validatore e formatter JSON
    ├── regex_tool.py    # Tester espressioni regolari
    ├── url_tool.py      # Encode/decode URL e Base64
    ├── hash_tool.py     # Generatore hash crittografici
    ├── uuid_tool.py     # Generatore identificativi UUID
    ├── timestamp_tool.py# Convertitore data ↔ Unix
    ├── jwt_tool.py      # Decodificatore token JWT
    └── color_tool.py    # Convertitore colore HEX/RGB/HSL
```

---

## 🤝 Contribuire

Le pull request sono benvenute. Per modifiche significative, apri prima un'issue per discutere cosa vorresti cambiare.

1. Fai un fork della repository
2. Crea un branch (`git checkout -b feature/il-tuo-strumento`)
3. Fai commit delle tue modifiche
4. Pusha sul branch (`git push origin feature/il-tuo-strumento`)
5. Apri una pull request

---

## 📄 Licenza

Distribuito sotto licenza MIT. Vedi il file `LICENSE` per maggiori informazioni.

---

Sviluppato con ❤️ per la comunità degli sviluppatori.
