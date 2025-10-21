import os

FOLDERS = ['logs', 'data/raw', 'data/processed', 'reports']
for f in FOLDERS:
    os.makedirs(f, exist_ok=True)
    print(f'Ensured: {f}')
