# # gui.py - Interface graphique Tkinter pour AES-128 (CBC par défaut, support fichiers binaires)

# import tkinter as tk
# from tkinter import filedialog, messagebox, ttk
# import os
# from aes import AES

# def pad(data: bytes) -> bytes:
#     padding_len = 16 - (len(data) % 16)
#     return data + bytes([padding_len] * padding_len)

# def unpad(data: bytes) -> bytes:
#     padding_len = data[-1]
#     if padding_len == 0 or padding_len > 16:
#         raise ValueError("Invalid padding")
#     return data[:-padding_len]

# def encrypt(data: bytes, key: bytes, use_cbc: bool = True) -> bytes:
#     data = pad(data)
#     aes = AES(key)

#     if not use_cbc:
#         ciphertext = b''
#         for i in range(0, len(data), 16):
#             ciphertext += aes.encrypt_block(data[i:i+16])
#         return ciphertext

#     # Mode CBC
#     iv = os.urandom(16)
#     ciphertext = iv
#     previous = iv
#     for i in range(0, len(data), 16):
#         block = data[i:i+16]
#         block = bytes(a ^ b for a, b in zip(block, previous))
#         encrypted = aes.encrypt_block(block)
#         ciphertext += encrypted
#         previous = encrypted
#     return ciphertext

# def decrypt(data: bytes, key: bytes, use_cbc: bool = True) -> bytes:
#     aes = AES(key)

#     if not use_cbc:
#         plaintext = b''
#         for i in range(0, len(data), 16):
#             plaintext += aes.decrypt_block(data[i:i+16])
#         return unpad(plaintext)

#     # Mode CBC
#     iv = data[:16]
#     ciphertext = data[16:]
#     plaintext = b''
#     previous = iv
#     for i in range(0, len(ciphertext), 16):
#         block = ciphertext[i:i+16]
#         dec_block = aes.decrypt_block(block)
#         plain_block = bytes(a ^ b for a, b in zip(dec_block, previous))
#         plaintext += plain_block
#         previous = block
#     return unpad(plaintext)

# class AESGUI:
#     def __init__(self):
#         self.root = tk.Tk()
#         self.root.title("AES-128 - Projet École")
#         self.root.geometry("700x500")
#         self.root.resizable(False, False)

#         # Variables
#         self.key_var = tk.StringVar()
#         self.mode_var = tk.BooleanVar(value=True)  # True = CBC
#         self.input_text = tk.Text(self.root, height=8, width=70)
#         self.output_text = tk.Text(self.root, height=8, width=70)
#         self.input_file_path = None  # Pour stocker le chemin du fichier chargé
#         self.output_data = None      # Pour stocker le résultat binaire

#         self.create_widgets()

#     def create_widgets(self):
#         ttk.Label(self.root, text="Clé AES-128 (32 caractères hex) :").pack(pady=5)
#         ttk.Entry(self.root, textvariable=self.key_var, width=50).pack()

#         ttk.Checkbutton(self.root, text="Utiliser mode CBC (recommandé)", 
#                        variable=self.mode_var).pack(pady=10)

#         ttk.Label(self.root, text="Texte ou contenu du fichier :").pack(anchor="w", padx=20)
#         self.input_text.pack(pady=5)

#         button_frame = ttk.Frame(self.root)
#         button_frame.pack(pady=10)

#         ttk.Button(button_frame, text="Chiffrer", command=self.encrypt_action).grid(row=0, column=0, padx=10)
#         ttk.Button(button_frame, text="Déchiffrer", command=self.decrypt_action).grid(row=0, column=1, padx=10)
#         ttk.Button(button_frame, text="Charger un fichier", command=self.load_file).grid(row=0, column=2, padx=10)
#         ttk.Button(button_frame, text="Sauvegarder le résultat", command=self.save_file).grid(row=0, column=3, padx=10)

#         ttk.Label(self.root, text="Résultat :").pack(anchor="w", padx=20)
#         self.output_text.pack(pady=5)

#     def get_key(self):
#         key_str = self.key_var.get().strip()
#         key = bytes.fromhex(key_str)
#         if len(key) != 16:
#             raise ValueError("La clé doit faire exactement 32 caractères hexadécimaux")
#         return key

#     def encrypt_action(self):
#         try:
#             key = self.get_key()
#             use_cbc = self.mode_var.get()
#             if self.input_file_path:  # Si fichier chargé, utilise le contenu binaire
#                 with open(self.input_file_path, "rb") as f:
#                     data = f.read()
#             else:  # Sinon, texte de la zone
#                 data = self.input_text.get("1.0", tk.END).strip().encode("utf-8")

#             self.output_data = encrypt(data, key, use_cbc)
#             self.display_result(self.output_data)
#             messagebox.showinfo("Succès", "Chiffrement terminé")
#         except Exception as e:
#             messagebox.showerror("Erreur", str(e))

#     def decrypt_action(self):
#         try:
#             key = self.get_key()
#             use_cbc = self.mode_var.get()
#             if self.input_file_path:  # Si fichier chargé, utilise le contenu binaire
#                 with open(self.input_file_path, "rb") as f:
#                     data = f.read()
#             else:  # Sinon, texte de la zone (hex)
#                 hex_text = self.input_text.get("1.0", tk.END).strip()
#                 data = bytes.fromhex(hex_text)

#             self.output_data = decrypt(data, key, use_cbc)
#             self.display_result(self.output_data)
#             messagebox.showinfo("Succès", "Déchiffrement terminé")
#         except Exception as e:
#             messagebox.showerror("Erreur", str(e))

#     def display_result(self, data: bytes):
#         self.output_text.delete("1.0", tk.END)
#         try:
#             text = data.decode("utf-8")
#             self.output_text.insert("1.0", text)
#         except UnicodeDecodeError:
#             self.output_text.insert("1.0", data.hex()[:500] + "... (contenu binaire)")

#     def load_file(self):
#         self.input_file_path = filedialog.askopenfilename()
#         if self.input_file_path:
#             with open(self.input_file_path, "rb") as f:
#                 content = f.read()
#             self.input_text.delete("1.0", tk.END)
#             try:
#                 text = content.decode("utf-8")[:500]
#                 self.input_text.insert("1.0", text + "... (fichier chargé)")
#             except UnicodeDecodeError:
#                 self.input_text.insert("1.0", content.hex()[:500] + "... (fichier binaire chargé)")
#             messagebox.showinfo("Fichier chargé", os.path.basename(self.input_file_path))

#     def save_file(self):
#         if not self.output_data:
#             messagebox.showwarning("Attention", "Aucun résultat à sauvegarder")
#             return
#         file_path = filedialog.asksaveasfilename(defaultextension=".enc")
#         if file_path:
#             with open(file_path, "wb") as f:
#                 f.write(self.output_data)
#             messagebox.showinfo("Succès", f"Fichier sauvegardé : {file_path}")

#     def run(self):
#         self.root.mainloop()

# if __name__ == "__main__":
#     app = AESGUI()
#     app.run()



# gui.py - Interface graphique Tkinter pour AES-128 (CBC par défaut, design moderne)

# gui.py - Interface graphique Tkinter pour AES-128 (design moderne, UX améliorée)

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
from aes import AES

def pad(data: bytes) -> bytes:
    padding_len = 16 - (len(data) % 16)
    return data + bytes([padding_len] * padding_len)

def unpad(data: bytes) -> bytes:
    if len(data) == 0:
        raise ValueError("Données vides")
    padding_len = data[-1]
    if padding_len == 0 or padding_len > 16:
        raise ValueError("Padding invalide")
    return data[:-padding_len]

def encrypt(data: bytes, key: bytes, use_cbc: bool = True) -> bytes:
    if len(data) == 0:
        raise ValueError("Aucune donnée à chiffrer")
    data = pad(data)
    aes = AES(key)

    if not use_cbc:
        ciphertext = b''
        for i in range(0, len(data), 16):
            ciphertext += aes.encrypt_block(data[i:i+16])
        return ciphertext

    # Mode CBC
    iv = os.urandom(16)
    ciphertext = iv
    previous = iv
    for i in range(0, len(data), 16):
        block = data[i:i+16]
        block = bytes(a ^ b for a, b in zip(block, previous))
        encrypted = aes.encrypt_block(block)
        ciphertext += encrypted
        previous = encrypted
    return ciphertext

def decrypt(data: bytes, key: bytes, use_cbc: bool = True) -> bytes:
    if len(data) % 16 != 0:
        raise ValueError("Données invalides : longueur non multiple de 16 octets")
    aes = AES(key)

    if not use_cbc:
        if len(data) == 0:
            raise ValueError("Données vides")
        plaintext = b''
        for i in range(0, len(data), 16):
            plaintext += aes.decrypt_block(data[i:i+16])
        return unpad(plaintext)

    # Mode CBC
    if len(data) < 16:
        raise ValueError("Données invalides pour CBC : trop courtes pour IV")
    iv = data[:16]
    ciphertext = data[16:]
    plaintext = b''
    previous = iv
    for i in range(0, len(ciphertext), 16):
        block = ciphertext[i:i+16]
        dec_block = aes.decrypt_block(block)
        plain_block = bytes(a ^ b for a, b in zip(dec_block, previous))
        plaintext += plain_block
        previous = block
    return unpad(plaintext)

class AESGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("AES-128 - Projet École")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        self.root.configure(bg="#f0f4f8")  # Fond moderne clair

        # Style moderne
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("TLabel", font=("Helvetica", 12), background="#f0f4f8")
        style.configure("TButton", font=("Helvetica", 12, "bold"), padding=10, background="#4a90e2", foreground="white")
        style.configure("TCheckbutton", font=("Helvetica", 12), background="#f0f4f8")
        style.configure("TEntry", font=("Helvetica", 12))
        style.map("TButton", background=[("active", "#357abd")])

        # Variables
        self.key_var = tk.StringVar()
        self.mode_var = tk.BooleanVar(value=True)  # True = CBC
        self.input_text = tk.Text(self.root, height=10, width=80, font=("Monaco", 11), bg="white", bd=0, relief="flat", highlightthickness=1, highlightbackground="#d1d5db")
        self.output_text = tk.Text(self.root, height=10, width=80, font=("Monaco", 11), bg="white", bd=0, relief="flat", highlightthickness=1, highlightbackground="#d1d5db")
        self.input_file_path = None
        self.input_data = None  # Contenu binaire input
        self.output_data = None
        self.status_var = tk.StringVar(value="Prêt...")  # Status bar

        self.create_widgets()

    def create_widgets(self):
        # En-tête
        header = ttk.Label(self.root, text="Outil de Chiffrement AES-128", font=("Helvetica", 18, "bold"), background="#f0f4f8")
        header.pack(pady=20)

        # Clé
        key_frame = ttk.Frame(self.root)
        key_frame.pack(pady=10)
        ttk.Label(key_frame, text="Clé AES-128 (32 hex) :").grid(row=0, column=0, padx=10)
        ttk.Entry(key_frame, textvariable=self.key_var, width=40).grid(row=0, column=1)

        # Mode CBC
        ttk.Checkbutton(self.root, text="Mode CBC (recommandé pour la sécurité)", variable=self.mode_var).pack(pady=10)

        # Zone input
        ttk.Label(self.root, text="Texte ou fichier à traiter :").pack(anchor="w", padx=20)
        input_frame = ttk.Frame(self.root)
        input_frame.pack(fill=tk.X, padx=20)
        input_scroll = tk.Scrollbar(input_frame, orient="vertical", command=self.input_text.yview)
        self.input_text.config(yscrollcommand=input_scroll.set)
        self.input_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        input_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        # Boutons
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=20)
        ttk.Button(button_frame, text="🔒 Chiffrer", command=self.encrypt_action).grid(row=0, column=0, padx=15)
        ttk.Button(button_frame, text="🔓 Déchiffrer", command=self.decrypt_action).grid(row=0, column=1, padx=15)
        ttk.Button(button_frame, text="📁 Charger Fichier", command=self.load_file).grid(row=0, column=2, padx=15)
        ttk.Button(button_frame, text="💾 Sauvegarder", command=self.save_file).grid(row=0, column=3, padx=15)
        ttk.Button(button_frame, text="🗑 Effacer", command=self.clear_all).grid(row=0, column=4, padx=15)

        # Zone output
        ttk.Label(self.root, text="Résultat :").pack(anchor="w", padx=20)
        output_frame = ttk.Frame(self.root)
        output_frame.pack(fill=tk.X, padx=20)
        output_scroll = tk.Scrollbar(output_frame, orient="vertical", command=self.output_text.yview)
        self.output_text.config(yscrollcommand=output_scroll.set)
        self.output_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        output_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        # Status bar
        status_bar = ttk.Label(self.root, textvariable=self.status_var, font=("Helvetica", 10, "italic"), background="#f0f4f8", foreground="#6b7280")
        status_bar.pack(pady=10, anchor="w", padx=20)

    def get_key(self):
        key_str = self.key_var.get().strip()
        if len(key_str) != 32 or not all(c in "0123456789abcdefABCDEF" for c in key_str):
            raise ValueError("Clé invalide : doit être 32 caractères hexadécimaux")
        return bytes.fromhex(key_str)

    def encrypt_action(self):
        self.status_var.set("Chiffrement en cours...")
        self.root.update()
        try:
            key = self.get_key()
            use_cbc = self.mode_var.get()
            if self.input_data is not None:
                data = self.input_data
            else:
                text = self.input_text.get("1.0", tk.END).strip()
                if not text:
                    raise ValueError("Aucun texte à chiffrer")
                data = text.encode("utf-8")

            self.output_data = encrypt(data, key, use_cbc)
            self.display_result(self.output_data)
            self.status_var.set("Chiffrement terminé avec succès !")
            messagebox.showinfo("Succès", "Chiffrement terminé ! Résultat prêt à sauvegarder.")
        except Exception as e:
            self.status_var.set("Erreur lors du chiffrement")
            messagebox.showerror("Erreur", str(e))

    def decrypt_action(self):
        self.status_var.set("Déchiffrement en cours...")
        self.root.update()
        try:
            key = self.get_key()
            use_cbc = self.mode_var.get()
            if self.input_data is not None:
                data = self.input_data
            else:
                hex_text = self.input_text.get("1.0", tk.END).strip()
                if not hex_text:
                    raise ValueError("Aucun texte hex à déchiffrer")
                data = bytes.fromhex(hex_text)

            self.output_data = decrypt(data, key, use_cbc)
            self.display_result(self.output_data)
            self.status_var.set("Déchiffrement terminé avec succès !")
            messagebox.showinfo("Succès", "Déchiffrement terminé ! Résultat prêt à sauvegarder.")
        except Exception as e:
            self.status_var.set("Erreur lors du déchiffrement")
            messagebox.showerror("Erreur", str(e))

    def display_result(self, data: bytes):
        self.output_text.delete("1.0", tk.END)
        try:
            text = data.decode("utf-8")
            self.output_text.insert("1.0", text)
        except UnicodeDecodeError:
            self.output_text.insert("1.0", data.hex() + "\n\n(Contenu binaire complet - Utilisez 'Sauvegarder' pour l'enregistrer)")

    def load_file(self):
        self.input_file_path = filedialog.askopenfilename(title="Choisir un fichier", filetypes=[("Tous fichiers", "*.*")])
        if self.input_file_path:
            with open(self.input_file_path, "rb") as f:
                self.input_data = f.read()
            self.input_text.delete("1.0", tk.END)
            self.input_text.insert("1.0", f"Fichier chargé : {os.path.basename(self.input_file_path)}\nTaille : {len(self.input_data)} octets\n\nPrévisualisation hex : {self.input_data.hex()[:200]}...")
            self.status_var.set("Fichier prêt à traiter")
            messagebox.showinfo("Fichier chargé", "Le fichier est prêt. Choisissez Chiffrer ou Déchiffrer.")

    def save_file(self):
        if not self.output_data:
            self.status_var.set("Aucun résultat à sauvegarder")
            messagebox.showwarning("Attention", "Effectuez un chiffrement ou déchiffrement d'abord !")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".enc", title="Sauvegarder le résultat", filetypes=[("Fichier chiffré", "*.enc"), ("Tous fichiers", "*.*")])
        if file_path:
            with open(file_path, "wb") as f:
                f.write(self.output_data)
            self.status_var.set("Fichier sauvegardé avec succès")
            messagebox.showinfo("Succès", f"Résultat sauvegardé dans {os.path.basename(file_path)}")

    def clear_all(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)
        self.key_var.set("")
        self.input_file_path = None
        self.input_data = None
        self.output_data = None
        self.status_var.set("Tout effacé - Prêt pour une nouvelle opération")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = AESGUI()
    app.run()