import os

FOLDERS = ['logs', 'data_sto/raw', 'data_sto/processed', 'reports']
for f in FOLDERS:
    os.makedirs(f, exist_ok=True)
    print(f'Ensured: {f}')
