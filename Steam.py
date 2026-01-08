import json

import tkinter as tk

from tkinter import ttk, messagebox
 
CATALOGO_FILE = 'steam_catalog.json'
 
def carica_catalogo(file_path):

    try:

        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:

            catalogo = json.load(f)

        return catalogo

    except FileNotFoundError:

        messagebox.showerror("Errore", f"File catalogo non trovato: {file_path}")

        return []

    except json.JSONDecodeError:

        messagebox.showerror("Errore", f"Errore di lettura del JSON in: {file_path}")

        return []
 
def cerca_gioco(catalogo, termine_ricerca, tipo_ricerca):

    risultati = []

    if tipo_ricerca in ['Nome', 'Generi', 'Possessore']:

        termine = str(termine_ricerca).lower()

    for gioco in catalogo:

        if tipo_ricerca == 'Nome':

            if termine in gioco.get('Nome', '').lower():

                risultati.append(gioco)

        elif tipo_ricerca == 'Generi':

            generi_lista = [g.strip().lower() for g in gioco.get('Generi', []) if isinstance(gioco.get('Generi'), list)]

            if termine in generi_lista:

                risultati.append(gioco)

        elif tipo_ricerca == 'Possessore':

            possessori_lista = [p.strip().lower() for p in gioco.get('Possessore', []) if isinstance(gioco.get('Possessore'), list)]

            if termine in possessori_lista:

                risultati.append(gioco)


        elif tipo_ricerca == 'Prezzo':

            min_p, max_p = termine_ricerca

            prezzo_attuale = gioco.get('Prezzo', 0.0)

            if min_p <= prezzo_attuale <= max_p:

                risultati.append(gioco)

    return risultati
 
def avvia_ricerca():

    tipo = tipo_ricerca.get()


    if tipo == 'Prezzo':

        try:

            min_p = float(min_prezzo_entry.get())

            max_p = float(max_prezzo_entry.get())

            termine_ricerca_effettivo = (min_p, max_p)

            termine_visualizzato = f"tra {min_p} e {max_p}"

        except ValueError:

            messagebox.showerror("Errore", "Prezzi non validi. Inserire numeri.")

            return

    else:

        termine_ricerca_effettivo = input_ricerca.get()

        termine_visualizzato = termine_ricerca_effettivo 

    risultati = cerca_gioco(catalogo_steam, termine_ricerca_effettivo, tipo)
 
    output_box.delete('1.0', tk.END)

    if risultati:

        for gioco in risultati:

            possessori = ", ".join(gioco.get('Possessore', []))

            generi = ", ".join(gioco.get('Generi', []))

            editori = gioco.get('Editore', 'N/D')

            output_box.insert(tk.END, f"Trovato: {gioco['Nome']}\n")

            output_box.insert(tk.END, f"  Prezzo: {gioco.get('Prezzo', 'N/D')}\n")

            

            output_box.insert(tk.END, f"  Generi: {generi}\n")

            output_box.insert(tk.END, f"  Possessore(i): {possessori}\n")

            output_box.insert(tk.END, f"  Sviluppatore: {gioco.get('Sviluppatore', 'N/D')}\n")

            output_box.insert(tk.END, f"  Editore: {editori}\n")

            output_box.insert(tk.END, "-" * 30 + "\n")

    else:

        output_box.insert(tk.END, f"Nessun risultato per '{termine_visualizzato}' nel campo {tipo}.\n")
 
 
def aggiorna_input_ricerca(event):

    tipo_selezionato = tipo_ricerca.get()


    input_ricerca_label.grid_remove()

    input_ricerca_entry.grid_remove()

    min_prezzo_label.grid_remove()

    min_prezzo_entry.grid_remove()

    max_prezzo_label.grid_remove()

    max_prezzo_entry.grid_remove()


    if tipo_selezionato == 'Prezzo':

        min_prezzo_label.grid(column=0, row=1, sticky='w')

        min_prezzo_entry.grid(column=1, row=1, sticky='ew')

        max_prezzo_label.grid(column=0, row=2, sticky='w')

        max_prezzo_entry.grid(column=1, row=2, sticky='ew')

        cerca_button.grid(column=0, row=3, columnspan=2, pady=10)

    else:

        input_ricerca_label.grid(column=0, row=1, sticky='w')

        input_ricerca_entry.grid(column=1, row=1, sticky='ew')

        cerca_button.grid(column=0, row=2, columnspan=2, pady=10)
 
 
catalogo_steam = carica_catalogo(CATALOGO_FILE)
 
 
root = tk.Tk()

root.title("Ricerca Catalogo")
 
 
frame = ttk.Frame(root, padding="10")

frame.grid(row=0, column=0, sticky='nsew')

root.columnconfigure(0, weight=1)

frame.columnconfigure(1, weight=1)
 
 
ttk.Label(frame, text="Tipo di ricerca:").grid(column=0, row=0, sticky='w', pady=(0, 5))

tipo_ricerca = ttk.Combobox(frame, values=["Nome", "Generi", "Prezzo", "Possessore"], state='readonly')

tipo_ricerca.grid(column=1, row=0, sticky='ew', pady=(0, 5))

tipo_ricerca.current(0)
 
tipo_ricerca.bind("<<ComboboxSelected>>", aggiorna_input_ricerca)
 
 
input_ricerca_label = ttk.Label(frame, text="Termine di ricerca:")

input_ricerca_entry = ttk.Entry(frame)
 
input_ricerca = input_ricerca_entry 

min_prezzo_entry = ttk.Entry(frame) 

max_prezzo_entry = ttk.Entry(frame) 

min_prezzo_label = ttk.Label(frame, text="Prezzo minimo:")

max_prezzo_label = ttk.Label(frame, text="Prezzo massimo:")
 
 
cerca_button = ttk.Button(frame, text="Cerca", command=avvia_ricerca)
 
 
output_box = tk.Text(root, height=20, width=80, wrap='word')

output_box.grid(row=1, column=0, padx=10, pady=10, sticky='nsew')

root.rowconfigure(1, weight=1)
 
 
aggiorna_input_ricerca(None)
 
root.mainloop()
 