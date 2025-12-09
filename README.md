# Application de Notation Candidat

## Installation

1. Assurez-vous d'avoir Python installé.
2. Installez les dépendances :
   ```bash
   pip install -r requirements.txt
   ```

## Lancement de l'application

Si la commande `streamlit` ne fonctionne pas directement, utilisez `python -m streamlit` :

```bash
python -m streamlit run app.py
```

## Accès Réseau

Pour permettre à d'autres personnes sur le même réseau d'accéder à l'application :

1. Lancez l'application avec l'option `--server.address` :
   ```bash
   python -m streamlit run app.py --server.address 0.0.0.0
   ```
2. Trouvez votre adresse IP locale (tapez `ipconfig` dans le terminal).
3. Partagez l'URL (ex: `http://192.168.1.x:8501`) avec les autres utilisateurs.
