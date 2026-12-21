from pathlib import Path

from environ import Env

env = Env()
env.read_env(Path(__file__).resolve().parent.parent / '.env')
