import requests
from rich import print

def obtener_chiste():
    # URL de una API gratuita de chistes en español
    url = "https://v2.jokeapi.dev/joke/Any?lang=es&type=single"
    
    try:
        respuesta = requests.get(url)
        datos = respuesta.json()
        chiste = datos.get("joke", "No se encontró el chiste.")
        
        # Usamos 'rich' para imprimir con colores en la consola de Windows
        print("\n[bold magenta]¡Aquí tienes tu chiste![/bold magenta]")
        print(f"[bold cyan]> {chiste}[/bold cyan]\n")
        
    except Exception as e:
        print(f"[bold red]Error al conectar: {e}[/bold red]")

if __name__ == "__main__":
    obtener_chiste()
