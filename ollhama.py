import ollama
import os
from rich.console import console
from rich.panel import panel
from rich.markdown import markdown
from dotenv import load_dotevn

load_dotevn
MODELO= os.getenv("MODELO","qwen3:4b")
console = console()
historico = []

def exibir_bnner():
    console.print