# Tetris Python 🎮

Un'implementazione completa del classico gioco Tetris in Python utilizzando la libreria Pygame. Questo progetto offre un'esperienza di gioco fluida con tutti i meccanismi tradizionali del Tetris, inclusi rotazioni, hard drop, ghost piece e sistema di punteggio progressivo.

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![Pygame](https://img.shields.io/badge/pygame-v2.5.0+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🎯 Caratteristiche

### ✨ Funzionalità del Gioco
- **Tutti i 7 tetromini classici**: I, O, T, S, Z, J, L con forme e colori ufficiali
- **Sistema di rotazione avanzato**: Rotazione con wall-kick per movimenti fluidi
- **Ghost piece**: Visualizzazione della posizione di caduta
- **Hard drop**: Caduta istantanea con bonus punti
- **Soft drop**: Caduta accelerata con punti bonus
- **Line clearing**: Eliminazione automatica delle linee complete
- **Sistema di livelli**: Velocità crescente basata sulle linee eliminate
- **Punteggio progressivo**: Sistema di scoring tradizionale del Tetris

### 🎮 Controlli di Gioco
- **← →**: Movimento laterale
- **↓**: Soft drop (caduta accelerata)
- **↑**: Rotazione in senso orario
- **Spazio**: Hard drop (caduta istantanea)
- **P**: Pausa/Riprendi gioco
- **R**: Riavvia partita
- **ESC**: Esci dal gioco

### 🎨 Interfaccia Utente
- **Griglia di gioco visibile**: Bordi e linee guida
- **Preview del pezzo successivo**: Anteprima del prossimo tetromino
- **Statistiche in tempo reale**: Punteggio, livello, linee eliminate
- **Schermate di pausa e game over**: Con istruzioni chiare
- **Controlli intuitivi**: Layout familiare per i giocatori di Tetris

## 🏗️ Architettura del Progetto

```
tetris-python/
├── src/
│   └── tetris/
│       ├── __init__.py          # Package initialization
│       ├── constants.py         # Configurazioni e costanti di gioco
│       ├── tetromino.py         # Classe per i pezzi Tetris
│       ├── game_board.py        # Logica della griglia di gioco
│       ├── game.py              # Logica principale del gioco
│       └── renderer.py          # Sistema di rendering grafico
├── tests/
│   ├── test_tetromino.py        # Test per i tetromini
│   └── test_game_board.py       # Test per la griglia di gioco
├── assets/                      # Risorse grafiche (se presenti)
├── main.py                      # Entry point dell'applicazione
├── requirements.txt             # Dipendenze Python
├── pyproject.toml              # Configurazione del progetto
├── .gitignore                  # File da ignorare in Git
└── README.md                   # Documentazione
```

### 🧩 Componenti Principali

#### `constants.py`
Contiene tutte le configurazioni del gioco:
- Dimensioni finestra e griglia
- Definizioni dei tetromini (forme e colori)
- Parametri di velocità e punteggio
- Costanti grafiche

#### `tetromino.py`
Gestisce i singoli pezzi Tetris:
- Rappresentazione delle forme e rotazioni
- Logica di movimento e posizionamento
- Calcolo delle celle occupate

#### `game_board.py`
Gestisce la griglia di gioco:
- Validazione delle posizioni dei pezzi
- Posizionamento permanente dei tetromini
- Eliminazione delle linee complete
- Calcolo delle posizioni fantasma

#### `game.py`
Contiene la logica principale:
- Gestione del flusso di gioco
- Sistema di punteggio e livelli
- Generazione e gestione dei pezzi
- Stati di gioco (pausa, game over)

#### `renderer.py`
Sistema di rendering:
- Disegno della griglia e dei pezzi
- Interfaccia utente e statistiche
- Effetti visivi (ghost piece, animazioni)
- Schermate di stato

## 🚀 Installazione e Avvio

### Prerequisiti
- Python 3.8 o superiore
- pip (package manager Python)

### Installazione Rapida

1. **Clona il repository:**
```bash
git clone https://github.com/nmondella/tetris-python.git
cd tetris-python
```

2. **Crea un ambiente virtuale (raccomandato):**
```bash
python -m venv .venv

# Su macOS/Linux:
source .venv/bin/activate

# Su Windows:
.venv\Scripts\activate
```

3. **Installa le dipendenze:**
```bash
pip install -r requirements.txt
```

4. **Avvia il gioco:**
```bash
python main.py
```

### Installazione per Sviluppatori

Se vuoi contribuire al progetto o modificare il codice:

```bash
# Installa dipendenze di sviluppo
pip install -e ".[dev]"

# Esegui i test
python -m pytest tests/

# Formatta il codice
black src/ tests/

# Controlla lo stile del codice
flake8 src/ tests/
```

## 🎮 Come Giocare

### Obiettivo
L'obiettivo è creare linee orizzontali complete posizionando i tetromini che cadono. Quando una linea è completa, viene eliminata e tutto ciò che si trova sopra scende di una posizione.

### Meccaniche di Gioco

1. **Movimento**: Usa le frecce ← → per muovere i pezzi lateralmente
2. **Rotazione**: Premi ↑ per ruotare i pezzi in senso orario
3. **Caduta**: I pezzi cadono automaticamente; usa ↓ per accelerare
4. **Posizionamento**: Premi Spazio per far cadere istantaneamente un pezzo
5. **Punteggio**: Elimina più linee contemporaneamente per punteggi più alti

### Sistema di Punteggio

| Linee Eliminate | Punti Base | Formula |
|----------------|------------|---------|
| 1 linea        | 100        | 100 × livello |
| 2 linee        | 300        | 300 × livello |
| 3 linee        | 500        | 500 × livello |
| 4 linee (Tetris)| 800       | 800 × livello |

**Bonus aggiuntivi:**
- Soft drop: +1 punto per riga
- Hard drop: +2 punti per riga

### Progressione dei Livelli
- Il livello aumenta ogni 10 linee eliminate
- Velocità di caduta aumenta con il livello
- Punteggi più alti ai livelli superiori

## 🧪 Test

Il progetto include una suite di test per garantire la qualità del codice:

```bash
# Esegui tutti i test
python -m pytest tests/

# Esegui test specifici
python -m pytest tests/test_tetromino.py
python -m pytest tests/test_game_board.py

# Test con coverage
python -m pytest tests/ --cov=src/tetris
```

### Test Inclusi
- **test_tetromino.py**: Test per la logica dei tetromini
- **test_game_board.py**: Test per la griglia di gioco
- Validazione delle rotazioni e movimenti
- Test delle collisioni e posizionamenti
- Verifica della cancellazione delle linee

## 🔧 Configurazione

Puoi modificare vari aspetti del gioco editando `src/tetris/constants.py`:

```python
# Dimensioni della finestra
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

# Dimensioni della griglia
GRID_WIDTH = 10
GRID_HEIGHT = 20

# Velocità del gioco
INITIAL_FALL_SPEED = 500  # millisecondi
FAST_FALL_SPEED = 50

# Colori personalizzati
TETROMINO_COLORS = {
    'I': (0, 255, 255),    # Ciano
    'O': (255, 255, 0),    # Giallo
    # ... altri colori
}
```

## 🤝 Contribuzioni

Le contribuzioni sono benvenute! Segui questi passaggi:

1. **Fork del repository**
2. **Crea un branch per la tua feature:**
   ```bash
   git checkout -b feature/nuova-feature
   ```
3. **Commit delle modifiche:**
   ```bash
   git commit -m "Aggiungi nuova feature"
   ```
4. **Push del branch:**
   ```bash
   git push origin feature/nuova-feature
   ```
5. **Crea una Pull Request**

### Linee Guida per i Contributi
- Segui lo stile di codice esistente
- Aggiungi test per le nuove funzionalità
- Aggiorna la documentazione se necessario
- Usa commit message descrittivi

## 📝 Changelog

### v1.0.0 (2025-01-02)
- ✨ Prima release del gioco Tetris
- 🎮 Implementazione completa delle meccaniche base
- 🎨 Interfaccia grafica con Pygame
- 🧪 Suite di test completa
- 📚 Documentazione dettagliata

## 🐛 Problemi Noti

- Su alcuni sistemi macOS, il rendering potrebbe essere leggermente più lento
- La finestra di gioco ha dimensioni fisse (non ridimensionabile)

## 📋 TODO

- [ ] Aggiungere effetti sonori
- [ ] Implementare sistema di salvataggio punteggi
- [ ] Aggiungere modalità multiplayer
- [ ] Creare menu principale
- [ ] Implementare temi grafici personalizzabili
- [ ] Aggiungere animazioni per la cancellazione delle linee

## 📄 Licenza

Questo progetto è distribuito sotto licenza MIT. Vedi il file `LICENSE` per i dettagli completi.

## 👨‍💻 Autore

**Nicholas Mondella**
- GitHub: [@nmondella](https://github.com/nmondella)
- Email: n.mondella@campus.unimib.it

## 🙏 Ringraziamenti

- Alexey Pajitnov per aver creato il gioco originale Tetris
- La community Pygame per l'eccellente libreria
- Tutti i contributori e tester del progetto

---

⭐ Se ti piace questo progetto, lascia una stella su GitHub!

🎮 **Buon divertimento con Tetris!**