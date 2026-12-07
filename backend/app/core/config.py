from pathlib import Path
import os
ROOT = Path(__file__).resolve().parents[3]
MODEL = Path(os.getenv('HELMET_MODEL_PATH', str(ROOT/'models/v4/champion_best.pt'))).resolve()
SHA = '09e688d25d9ff7ac85ba85e4f5b06a71b59246cf1cee5779f0463c282b07560f'
MAX_BYTES = 10*1024*1024
MAX_PIXELS = 20_000_000
