# Projet AES-128 - École

Implémentation complète de l'Advanced Encryption Standard (AES-128) en Python.

## Fonctionnalités
- Chiffrement/déchiffrement en mode ECB et CBC (CBC recommandé).
- Gestion du padding PKCS7.
- Support pour textes et fichiers (y compris binaires comme images/PDF).
- Interface ligne de commande (`main.py`).
- Interface graphique Tkinter (`gui.py`).
- Tests unitaires (`tests.py`).

## Installation
1. Créez un environnement virtuel : `python -m venv venv`
2. Activez-le : `venv\Scripts\activate` (Windows)
3. Installez les outils : `pip install pylint black`

## Utilisation CLI
```bash
# Texte en CBC
python main.py encrypt --text "Mon message" 00112233445566778899aabbccddeeff

# Fichier en CBC
python main.py encrypt --file monfichier.txt 00112233445566778899aabbccddeeff

# Pour ECB : ajoutez --ecb
python main.py encrypt --file monfichier.txt --ecb 00112233445566778899aabbccddeeff