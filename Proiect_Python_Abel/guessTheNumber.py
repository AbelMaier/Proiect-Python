import tkinter as tk
import random

#  1. Configurari
CULOARE_FUNDAL = "#2c3e50"
CULOARE_BUTON = "#e67e22"
CULOARE_TEXT = "white"

# Definire font special pentru Emoji
FONT_EMOJI = ("Segoe UI Emoji", 12)
FONT_TITLU = ("Arial", 20, "bold")
FONT_NORMAL = ("Arial", 12)

# 2. Variabile globale
numar_secret = 0
vieti = 0


# 3. Functiile jocului
def incepe_joc_nou():
    global numar_secret
    global vieti

    numar_secret = random.randint(1, 100)
    vieti = 7

    label_titlu.config(text="Ghiceste Numarul (1-100)")


    label_mesaj.config(text="Scrie un numar si apasa Verifica", fg="white", font=FONT_NORMAL)

   # Folosire font Emoji
    label_vieti.config(text="Vieti: ❤️❤️❤️❤️❤️❤️❤️", font=FONT_EMOJI)

    entry_numar.delete(0, tk.END)
    entry_numar.config(state="normal")
    buton_verifica.config(state="normal", text="VERIFICA")
    entry_numar.focus()


def verifica_numar(event=None):
    global vieti
    text_introdus = entry_numar.get()

    try:
        numar_ghicit = int(text_introdus)
    except ValueError:
        label_mesaj.config(text="Te rog scrie doar cifre!", fg="red")
        entry_numar.delete(0, tk.END)
        return

    entry_numar.delete(0, tk.END)

    if numar_ghicit == numar_secret:
        label_mesaj.config(text=f"AI CÂȘTIGAT! 🏆\nNumărul era {numar_secret}!", fg="#2ecc71", font=FONT_EMOJI)
        opreste_joc()
        return

    vieti = vieti - 1
    # Actualizam vietile cu fontul EMOJI
    label_vieti.config(text="Vieti: " + "❤️" * vieti, font=FONT_EMOJI)

    if vieti == 0:
        label_mesaj.config(text=f"Ai pierdut! 😢\nNumărul era {numar_secret}", fg="red", font=FONT_EMOJI)
        opreste_joc()
        return

    diferenta = abs(numar_secret - numar_ghicit)
    mesaj = ""

    if numar_ghicit < numar_secret:
        mesaj = "Prea mic! "
    else:
        mesaj = "Prea mare! "

    if diferenta <= 10:
        mesaj = mesaj + "(Esti FOARTE aproape!) 🔥"
    elif diferenta > 50:
        mesaj = mesaj + "(Esti departe...) ❄️"

    # Folosire font EMOJI pentru foc/gheata
    label_mesaj.config(text=mesaj, fg="#f1c40f", font=FONT_EMOJI)


def opreste_joc():
    entry_numar.config(state="disabled")
    buton_verifica.config(state="disabled", text="STOP")


# 4. INTERFATA GRAFICA
window = tk.Tk()
window.title("Joc Ghiceste Numarul")
window.geometry("400x500")
window.config(bg=CULOARE_FUNDAL)

window.bind('<Return>', verifica_numar)

label_titlu = tk.Label(window, text="Ghiceste Numarul", font=FONT_TITLU, bg=CULOARE_FUNDAL, fg=CULOARE_TEXT)
label_titlu.pack(pady=30)

label_mesaj = tk.Label(window, text="Start...", font=FONT_NORMAL, bg=CULOARE_FUNDAL, fg=CULOARE_TEXT)
label_mesaj.pack(pady=10)

entry_numar = tk.Entry(window, font=("Arial", 18), justify="center")
entry_numar.pack(pady=10)

buton_verifica = tk.Button(window, text="VERIFICĂ", command=verifica_numar, font=("Arial", 12, "bold"),
                           bg=CULOARE_BUTON, fg="white")
buton_verifica.pack(pady=20, ipadx=20)

label_vieti = tk.Label(window, text="Vieti: ", font=FONT_EMOJI, bg=CULOARE_FUNDAL, fg="red")
label_vieti.pack(pady=10)

buton_reset = tk.Button(window, text="Joc Nou", command=incepe_joc_nou, bg="gray", fg="white")
buton_reset.pack(side="bottom", pady=20)

incepe_joc_nou()
window.mainloop()