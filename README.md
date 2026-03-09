# Bot DM All uniquement

Bot Discord minimal : une seule commande `+dmall`.

## Anti-rate-limit
- Delai 3-6 secondes entre chaque DM
- Retry automatique si rate limit (429)
- Cooldown 10 min entre chaque utilisation

## Installation
```
pip install -r requirements.txt
```

## Configuration
Fichier `.env` :
```
TOKEN=ton_token
```

## Lancement
```
python main.py
```

## Commande
`+dmall [message]` -> Tape `CONFIRMER` pour valider
"# dmall" 
