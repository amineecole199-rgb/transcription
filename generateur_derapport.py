from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def ajouter_section_dialogue(doc, titre_section, description, dialogue_list):
    """Ajoute une section complète avec titre et dialogue formaté"""
    doc.add_heading(titre_section, level=1)
    if description:
        p_desc = doc.add_paragraph(description)
        p_desc.paragraph_format.space_after = Pt(12)
    
    for speaker, text in dialogue_list:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        runner = p.add_run(f"{speaker} : ")
        runner.bold = True
        p.add_run(text)

def generer_rapport_final_complet():
    doc = Document()
    
    # Configuration de la police globale (Calibri 11)
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Calibri'
    font.size = Pt(11)

    # --- TITRE DU DOCUMENT ---
    titre = doc.add_heading('Rapport d\'Étude : L\'IA dans l\'Enseignement Supérieur', 0)
    titre.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # --- INTRODUCTION & OUTILS ---
    doc.add_heading('1. Méthodologie et Outils', level=1)
    doc.add_paragraph(
        "Ce document présente l'intégralité des résultats des enquêtes menées auprès des étudiants "
        "de l'ENSA Kénitra concernant leur perception de l'intelligence artificielle."
    )
    p_outils = doc.add_paragraph()
    p_outils.add_run("Protocole de collecte :").bold = True
    p_outils.add_run(
        " Les données ont été récoltées via deux canaux distincts : des entretiens en face à face "
        "et des enregistrements vocaux.\n"
    )
    p_outils.add_run("Traitement technique :").bold = True
    p_outils.add_run(
        " Les enquêtes vocales (n°2 et n°3) ont été transcrites automatiquement à l'aide du modèle "
        "de reconnaissance vocale "
    )
    p_outils.add_run("OpenAI Whisper").bold = True
    p_outils.add_run(", garantissant une fidélité optimale des propos recueillis.")

    # =========================================================================
    # ENQUÊTE 1 : FACE À FACE (Texte Intégral)
    # =========================================================================
    dialogue_1 = [
        ("Enquêteur", "Bonjour, on réalise une étude statistique sur la propagation de l'IA dans les études universitaires. Je vais répondre à cette question-là."),
        ("Enquêteur", "La première question c'est : êtes-vous favorable à ce que l'IA soit intégrée de manière accrue dans l'enseignement supérieur ?"),
        ("Répondant", "Oui, je suis pour, car l'IA n'est pas une option mais une nécessité pour rester pertinent."),
        ("Enquêteur", "La deuxième question : pensez-vous que l'IA est un outil essentiel pour préparer les étudiants au marché du travail futur ?"),
        ("Répondant", "Oui, je suis pour, car le marché du travail utilise déjà ces outils et nous devrons les maîtriser et les utiliser d'une manière critique et éthique."),
        ("Enquêteur", "Pensez-vous que l'IA dénature la relation essentielle entre l'enseignant et l'étudiant ?"),
        ("Répondant", "L'IA permet de libérer le temps pour des interactions humaines de haute qualité, mais le risque de dénaturation existe si l'IA remplace la présence humaine au lieu de l'assister."),
        ("Enquêteur", "L'adoption de l'IA étant inévitable, quelles mesures concrètes votre établissement devrait-il prendre pour limiter l'usage de l'IA et les risques de fraude ?"),
        ("Répondant", "L'établissement devrait nécessairement mettre en place des formations pour les étudiants et les enseignants sur l'IA, en plus de mettre des restrictions et des sanctions pour éviter la triche et les pratiques anti-éthiques.")
    ]
    ajouter_section_dialogue(doc, '2. Enquête n°1 : Interview Face à Face', "Mode : Entretien direct (Prise de notes).", dialogue_1)

    # =========================================================================
    # ENQUÊTE 2 : VOCALE - Abdillah (Texte Intégral)
    # =========================================================================
    dialogue_2 = [
        ("Enquêteur", "Bonjour, je m'appelle Zakaria Zaki. Je réalise une étude pour comprendre comment l'IA est perçue et utilisée par les acteurs de l'enseignement supérieur. Pourriez-vous vous présenter ?"),
        ("Abdillah", "Bonjour, je m'appelle Abdillah Benaoumar. Je suis étudiant en première année de Génie Industriel à l'ENSA de Kénitra (ENSAK)."),
        ("Enquêteur", "Êtes-vous favorable à ce que l'IA soit intégrée de manière accrue dans l'enseignement supérieur ?"),
        ("Abdillah", "Oui. Je pense que l'IA peut enrichir les méthodes pédagogiques et permettre des parcours d'apprentissage plus personnalisés."),
        ("Enquêteur", "Soutenez-vous l'idée que l'IA devrait réduire votre charge de travail ?"),
        ("Abdillah", "Oui. L'IA pourrait automatiser certaines tâches administratives ou de correction, ce qui permettrait aux enseignants de se concentrer davantage sur l'accompagnement des étudiants."),
        ("Enquêteur", "Pensez-vous que l'IA soit un outil essentiel pour préparer les étudiants au marché du travail futur ?"),
        ("Abdillah", "Oui. Les compétences numériques et l'usage raisonné de l'IA seront indispensables dans la plupart des secteurs professionnels."),
        ("Enquêteur", "Quel est selon vous l'avantage majeur qu'elle pourrait apporter à votre activité spécifique ?"),
        ("Abdillah", "La capacité à fournir un feedback instantané et personnalisé aux étudiants, notamment dans les exercices de langue et de programmation, tout en détectant rapidement les difficultés individuelles."),
        ("Enquêteur", "Pensez-vous que l'IA risque d'accentuer la fracture numérique et les inégalités entre les étudiants ?"),
        ("Abdillah", "Je suis tout à fait d'accord. Sans un accès équitable à ces outils et une formation adaptée, l'IA pourrait effectivement creuser les écarts."),
        ("Enquêteur", "L'utilisation de l'IA risque-t-elle de réduire l'esprit critique ou la capacité d'analyse des étudiants ?"),
        ("Abdillah", "J'ai un point de vue neutre sur ce point. Cela dépend de la manière dont l'IA est utilisée. Si elle est intégrée comme un outil d'aide et non comme une solution miracle, elle peut, au contraire, stimuler la réflexion."),
        ("Enquêteur", "Enfin, pensez-vous que l'IA dénature la relation essentielle entre l'enseignant et l'étudiant ?"),
        ("Abdillah", "Non, je suis contre cette idée. Je ne pense pas que l'IA nuise à cette relation. Elle peut, au contraire, libérer du temps pour renforcer les interactions humaines, à condition qu'elle soit utilisée de manière complémentaire."),
        ("Enquêteur", "Quelles mesures concrètes votre établissement devrait-il prendre en priorité pour gérer les risques ?"),
        ("Abdillah", "Mon établissement devrait prioritairement mettre en place une charte éthique encadrant l'usage de l'IA, organiser des ateliers de sensibilisation aux biais algorithmiques et créer un dispositif d'accompagnement technique et pédagogique pour tous les enseignants et étudiants.")
    ]
    ajouter_section_dialogue(doc, '3. Enquête n°2 : Collecte Vocale', "Répondant : Abdillah Benaoumar (Transcription Whisper).", dialogue_2)

    # =========================================================================
    # ENQUÊTE 3 : VOCALE - Hicham Boujmaa (Texte Intégral)
    # =========================================================================
    dialogue_3 = [
        ("Enquêteur", "Bonjour, je m'appelle Zakaria Zaki. Je réalise une étude pour comprendre comment l'IA est perçue. Pourriez-vous vous présenter ?"),
        ("Hicham", "Bonjour, je m'appelle Hicham Boujmaa, étudiant en première année cycle d'ingénieur à l'ENSA Kénitra."),
        ("Enquêteur", "Êtes-vous favorable à ce que l'IA soit intégrée de manière accrue dans l'enseignement supérieur ?"),
        ("Hicham", "Je suis ouvert à son intégration, mais avec une prudence extrême et un cadre réglementaire solide pour éviter les dérives."),
        ("Enquêteur", "Soutenez-vous l'idée que l'IA devrait réduire votre charge de travail ?"),
        ("Hicham", "Pour les tâches répétitives comme la gestion des plannings ou la première lecture de certains travaux, cela pourrait être bénéfique. Cependant, le cœur de mon métier ne doit pas être délégué."),
        ("Enquêteur", "Pensez-vous que l'IA est un outil essentiel pour préparer les étudiants au marché du travail futur ?"),
        ("Hicham", "Je suis pour. Indéniablement, ils devront comprendre, interagir avec et réguler ces outils. L'ignorer serait une faute professionnelle."),
        ("Enquêteur", "Quel est l'avantage majeur qu'elle pourrait apporter à votre activité spécifique ?"),
        ("Hicham", "L'analyse sémantique avancée pour aider les étudiants à mieux structurer leur raisonnement juridique et à identifier les failles dans leur argumentaire, en complément d'un tutorat humain."),
        ("Enquêteur", "Pensez-vous que l'IA risque d'accentuer la fracture numérique et les inégalités entre les étudiants ?"),
        ("Hicham", "C'est ma plus grande crainte. L'accès inégal à une connexion de qualité, à du matériel performant et à la littératie numérique créera des classes d'étudiants distinctes."),
        ("Enquêteur", "L'utilisation de l'IA risque-t-elle d'altérer l'esprit critique ou la capacité d'analyse des étudiants ?"),
        ("Hicham", "Bien sûr. Le risque est réel. Si les étudiants utilisent l'IA comme une boîte noire qui donne des réponses sans exiger de comprendre le processus, l'enseignement doit se concentrer sur la méthode."),
        ("Enquêteur", "Enfin, l'IA dénature-t-elle la relation essentielle entre l'enseignant et l'étudiant ?"),
        ("Hicham", "Je suis neutre. Elle peut la dénaturer si on la laisse remplacer l'interaction. Mais elle peut aussi la transformer et l'enrichir en permettant un suivi plus individualisé des progrès de chaque étudiant."),
        ("Enquêteur", "Quelle mesure votre établissement devrait-il prendre en priorité pour gérer les risques ?"),
        ("Hicham", "La priorité absolue devrait être la formation obligatoire de tous les personnels académiques aux enjeux de l'IA. Parallèlement, l'établissement doit investir dans un fonds de solidarité numérique pour garantir l'accès équitable aux outils.")
    ]
    ajouter_section_dialogue(doc, '4. Enquête n°3 : Collecte Vocale', "Répondant : Hicham Boujmaa (Transcription Whisper).", dialogue_3)

    # --- CONCLUSION ---
    doc.add_heading('5. Conclusion Générale', level=1)
    doc.add_paragraph(
        "Au terme de ces trois enquêtes, une tendance forte se dégage : l'intégration de l'intelligence artificielle "
        "dans le cursus d'ingénieur est perçue non plus comme une option, mais comme une nécessité professionnelle incontournable.\n\n"
        "Les étudiants interrogés (Abdillah Benaoumar et Hicham Boujmaa) ainsi que le panel de l'enquête directe s'accordent sur les bénéfices potentiels : "
        "personnalisation de l'apprentissage, gain de temps sur les tâches répétitives et préparation au marché du travail.\n\n"
        "Cependant, cette ouverture technologique s'accompagne de conditions strictes : "
        "la mise en place d'une charte éthique, la lutte contre la fracture numérique et, surtout, le maintien de la relation "
        "humaine enseignant-étudiant au centre de la pédagogie."
    )

    # --- SAUVEGARDE ---
    nom_fichier = 'Rapport_Final_Complet_Whisper.docx'
    doc.save(nom_fichier)
    print(f"✅ Document généré avec succès : {nom_fichier}")

if __name__ == "__main__":
    generer_rapport_final_complet()