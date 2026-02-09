import whisper
import os

# 1. Charger le modèle une seule fois
# "small" est le meilleur compromis vitesse/précision pour le français.
# Utilise "medium" si tu as un bon PC et veux plus de précision.
print("Chargement du modèle Whisper... (cela peut prendre quelques secondes)")
model = whisper.load_model("small")

# Extensions de fichiers à chercher
extensions_audio = (".mp3", ".wav", ".m4a", ".flac")

# 2. Scanner le dossier actuel
fichiers = [f for f in os.listdir(".") if f.lower().endswith(extensions_audio)]

if not fichiers:
    print("❌ Aucun fichier audio trouvé dans ce dossier !")
else:
    print(f"📂 Fichiers trouvés : {len(fichiers)}")

# 3. Boucle sur chaque fichier
for fichier in fichiers:
    print(f"\n🔄 Traitement de : {fichier} ...")

    # Transcription (Force la langue française)
    # fp16=False évite les avertissements sur les processeurs standard
    result = model.transcribe(fichier, language="fr", fp16=False)

    texte = result["text"].strip()

    # 4. Sauvegarder le résultat dans un fichier .txt
    nom_txt = os.path.splitext(fichier)[0] + ".txt"
    with open(nom_txt, "w", encoding="utf-8") as f:
        f.write(texte)

    print(f"✅ Terminé ! Sauvegardé dans : {nom_txt}")

print("\n🎉 Tout est fini !")
