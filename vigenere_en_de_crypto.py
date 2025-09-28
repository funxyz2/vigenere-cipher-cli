from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

# Hàm chuyển chữ -> số (A=0, B=1, ..., Z=25)
def char_to_num(c):
    return ord(c.upper()) - ord('A')

# Hàm chuyển số -> chữ
def num_to_char(n):
    return chr(n + ord('A'))

# Encrypt theo công thức Vigenère
def vigenere_encrypt(plaintext, key):
    ciphertext = ""
    m = len(key)
    for i, c in enumerate(plaintext):
        if c.isalpha():
            pi = char_to_num(c)
            ki = char_to_num(key[i % m])
            ci = (pi + ki) % 26
            ciphertext += num_to_char(ci)
        else:
            ciphertext += c
    return ciphertext

# Decrypt theo công thức Vigenère
def vigenere_decrypt(ciphertext, key):
    plaintext = ""
    m = len(key)
    for i, c in enumerate(ciphertext):
        if c.isalpha():
            ci = char_to_num(c)
            ki = char_to_num(key[i % m])
            pi = (ci - ki + 26) % 26
            plaintext += num_to_char(pi)
        else:
            plaintext += c
    return plaintext

console = Console()
console.rule("[bold green]VIGENÈRE CIPHER CLI[/bold green]")
while True:
    action = Prompt.ask("[magenta]Chọn chức năng", choices=["encrypt", "decrypt", "exit"], default="encrypt")
    if action == "exit":
        console.print("\n[cyan]Tạm biệt![/cyan]")
        break

    msg = Prompt.ask("[yellow]Nhập văn bản cần xử lý")
    key = Prompt.ask("[yellow]Nhập khóa (key)")

    if action == "encrypt":
        result = vigenere_encrypt(msg, key)
        title = "[bold blue]KẾT QUẢ MÃ HÓA[/bold blue]"
    else:
        result = vigenere_decrypt(msg, key)
        title = "[bold blue]KẾT QUẢ GIẢI MÃ[/bold blue]"

    console.print(Panel.fit(result, title=title, subtitle="Bấm Enter để tiếp tục", border_style="green"))
