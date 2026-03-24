import shutil
from pathlib import Path
import config

def create_backup(name: str):
    destination = Path(config.INSTANCE_DIR) / f"{name}.db"
    shutil.copy2(config.DATABASE_PATH, destination)
    return str(destination)
