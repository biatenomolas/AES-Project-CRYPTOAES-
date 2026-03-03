# Rapport Projet AES-128

## Introduction
Ce projet implémente l’algorithme AES-128 from scratch en Python, avec modes ECB et CBC.

## Architecture
- `utils.py` : Tables S-Box, multiplication Galois.
- `aes.py` : Expansion clé, rounds (SubBytes, ShiftRows, MixColumns, AddRoundKey).
- `main.py` : Interface CLI avec padding.
- `gui.py` : Interface Tkinter pour facilité d’utilisation.
- `tests.py` : Tests NIST pour validation.

## Exemples
Voir README pour utilisation.

## Améliorations possibles
- Ajouter mode CTR ou GCM.
- Support multithread pour gros fichiers.

## Conclusion
Projet éducatif sur la cryptographie symétrique.