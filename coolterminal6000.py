from rich.console import Console 
from rich.panel import Panel 
from rich import box

console = Console()

def banner():
    console.print(Panel(
        "[bold yellow]WEB[/bold yellow][bold white]CRAWLER[/bold white]",
        subtitle="web crawler by -ripmybedtimes",
        border_style="#F1E685",
        padding=(1, 3),
        box=box.DOUBLE
    ))
    console.print("\n" * 8)


def success(string):
    console.rule("", style="#FFB52E", align="left", characters="=")
    console.print(f"  [bold green][:D][/bold green] {string}")
    
def info(string):
    console.rule("", style="#FFB52E", align="left", characters="=")
    console.print(f"  [bold cyan][!!!][/bold cyan] {string}")

def error(string):
    console.rule("", style="#FFB52E", align="left", characters="=")
    console.print(f"  [bold red][;>;][/bold red] {string}")

def goodbye(string):

    console.rule("", style="#ECDCBF", align="left", characters="o-----o")
    console.print(f"  {string}")
    console.rule("", style="#ECDCBF", align="left", characters="o-----o")