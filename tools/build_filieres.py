#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère les 4 pages filières (filieres/*.html) à partir des données
du catalogue des formations ESMM (brochure bilingue FR/AR).

Usage :  python3 tools/build_filieres.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FILIERES = [
    # ----------------------------------------------------------------
    dict(
        slug="sante", photo="nurse2", color="--sante", icon="icon-sante",
        name_fr="Soins Infirmiers", name_ar="العلوم التمريضية",
        tag_fr="Le soin au cœur du métier, l'allemand au cœur du cursus : un diplôme conforme au référentiel du Ministère de la Santé et une passerelle vers l'Allemagne.",
        tag_ar="العناية في صميم المهنة، والألمانية في صميم التكوين: دبلوم مطابق لمرجعية وزارة الصحة وجسر نحو ألمانيا.",
        t_title_fr="Technicien — Infirmier Polyvalent", t_title_ar="تقني — ممرض متعدد الاختصاصات",
        badges=[
            ("icon-cal", "Durée", "المدة", "2 ans (4 semestres) + stages", "سنتان (4 فصول) + تداريب"),
            ("icon-doc", "Accès", "الولوج", "Bac (Sciences/SVT), test + entretien", "الباكالوريا (علوم)، اختبار + مقابلة"),
            ("icon-shield", "Conformité", "المرجعية", "Référentiel du Ministère de la Santé", "دليل وزارة الصحة"),
        ],
        t_sems=[
            ("S1", "Fondamentaux", "الأساسيات", [
                ("Anatomie-physiologie 1", "التشريح ووظائف الأعضاء 1"),
                ("Biologie cellulaire et microbiologie", "علم الخلية والأحياء الدقيقة"),
                ("Soins infirmiers de base (hygiène, constantes)", "التمريض الأساسي (النظافة، العلامات الحيوية)"),
                ("Terminologie médicale et communication", "المصطلحات الطبية والتواصل"),
                ("Anglais médical 1 / Éthique", "الإنجليزية الطبية 1 / الأخلاقيات"),
                ("Allemand A1 (initiation)", "الألمانية A1 (تمهيدي)"),
            ]),
            ("S2", "Soins généraux", "العلاجات العامة", [
                ("Anatomie-physiologie 2", "التشريح ووظائف الأعضاء 2"),
                ("Pharmacologie de base", "علم الأدوية الأساسي"),
                ("Soins en médecine et chirurgie", "التمريض في الطب والجراحة"),
                ("Asepsie et prévention des infections", "التعقيم والوقاية من العدوى"),
                ("Allemand A2", "الألمانية A2"),
                ("Stage hospitalier (4 sem.)", "تدريب استشفائي (4 أسابيع)"),
            ]),
            ("S3", "Spécialités cliniques", "التخصصات السريرية", [
                ("Soins en pédiatrie et maternité", "تمريض الأطفال والولادة"),
                ("Soins en urgences et réanimation", "تمريض المستعجلات والإنعاش"),
                ("Nutrition et diététique appliquée", "التغذية والحمية التطبيقية"),
                ("Psychologie du patient", "سيكولوجية المريض"),
                ("Allemand B1", "الألمانية B1"),
                ("Stage clinique (6 sem.)", "تدريب سريري (6 أسابيع)"),
            ]),
            ("S4", "Professionnalisation", "الإدماج المهني", [
                ("Soins aux personnes âgées et chroniques", "تمريض المسنين والأمراض المزمنة"),
                ("Santé publique et éducation thérapeutique", "الصحة العمومية والتربية العلاجية"),
                ("Allemand B2 · prépa telc B2 Pflege", "الألمانية B2 · تحضير telc B2 Pflege"),
                ("Gestion d'une unité de soins", "تدبير وحدة العلاجات"),
                ("Stage de fin d'études (8 sem.)", "تدريب نهاية الدراسة (8 أسابيع)"),
                ("Projet de fin d'études (PFE)", "مشروع نهاية الدراسة"),
            ]),
        ],
        t_debouches_fr="Hôpital public/privé, polyclinique, cabinet médical, infirmerie scolaire, industrielle ou hôtelière, exercice libéral.",
        t_debouches_ar="المستشفيات العمومية والخاصة، المصحات، العيادات الطبية، التمريض المدرسي/الصناعي/الفندقي، الممارسة الحرة.",
        ts_title_fr="Technicien Spécialisé — Sciences Infirmières", ts_title_ar="تقني متخصص — العلوم التمريضية",
        ts_options_fr="Options : Bloc opératoire &amp; Anesthésie · Soins d'urgence · Santé communautaire",
        ts_options_ar="المسالك: قاعة العمليات والتخدير · المستعجلات · الصحة المجتمعية",
        ts_sems=[
            ("S5", "Approfondissement", "التعميق", [
                ("Sciences infirmières avancées", "العلوم التمريضية المتقدمة"),
                ("Module de l'option (instrumentation / triage…)", "وحدة المسلك (الأدوات / الفرز…)"),
                ("Pharmacologie clinique approfondie", "علم الأدوية السريري المعمق"),
                ("Méthodologie de recherche en soins", "منهجية البحث في التمريض"),
                ("Anglais médical 2", "الإنجليزية الطبية 2"),
            ]),
            ("S6", "Spécialisation & insertion", "التخصص والإدماج", [
                ("Gestion et qualité des soins", "تدبير وجودة العلاجات"),
                ("Encadrement d'équipe et tutorat", "تأطير الفريق والتكوين"),
                ("Stage spécialisé long (12 sem.)", "تدريب تخصصي طويل (12 أسبوعا)"),
                ("Mémoire professionnel", "بحث مهني"),
            ]),
        ],
        ts_debouches_fr="Infirmier référent, infirmier spécialisé (bloc/urgences), coordinateur de soins. Poursuite : Master / cadre de santé.",
        ts_debouches_ar="ممرض مرجعي، ممرض متخصص (العمليات/المستعجلات)، منسق العلاجات. متابعة نحو الماستر / إطار صحي.",
        mobility_fr="Allemand telc B2 Pflege → Allemagne · TOEIC (anglais) → Canada · TEF Canada (français) → Canada",
        mobility_ar="الألمانية telc B2 Pflege ← ألمانيا · TOEIC (الإنجليزية) ← كندا · TEF Canada (الفرنسية) ← كندا",
        chips=["telc B2 Pflege", "TOEIC", "TEF Canada"],
    ),
    # ----------------------------------------------------------------
    dict(
        slug="laboratoire", photo="lab", color="--labo", icon="icon-labo",
        name_fr="Analyses Biomédicales (Laboratoire)", name_ar="التحاليل الطبية (المختبر)",
        tag_fr="La rigueur scientifique au service de la santé : du laboratoire d'analyses médicales au contrôle qualité industriel, avec la norme ISO 15189 au programme.",
        tag_ar="الدقة العلمية في خدمة الصحة: من مختبر التحاليل الطبية إلى مراقبة الجودة الصناعية، مع معيار ISO 15189 في البرنامج.",
        t_title_fr="Technicien — Analyses Biologiques et Biomédicales", t_title_ar="تقني — التحاليل البيولوجية والطبية",
        badges=[
            ("icon-cal", "Durée", "المدة", "2 ans (4 semestres) + stages", "سنتان (4 فصول) + تداريب"),
            ("icon-doc", "Accès", "الولوج", "Bac scientifique (SVT/PC), test + entretien", "باكالوريا علمية، اختبار + مقابلة"),
            ("icon-cert", "Atout", "المزية", "Débouchés santé + industrie + recherche", "منافذ في الصحة والصناعة والبحث"),
        ],
        t_sems=[
            ("S1", "Bases scientifiques", "الأسس العلمية", [
                ("Chimie générale et organique", "الكيمياء العامة والعضوية"),
                ("Biologie cellulaire et moléculaire", "علم الخلية والبيولوجيا الجزيئية"),
                ("Mathématiques et statistiques appliquées", "الرياضيات والإحصاء التطبيقي"),
                ("Sécurité et bonnes pratiques (BPL)", "السلامة والممارسات الجيدة للمختبر"),
                ("Anglais scientifique 1", "الإنجليزية العلمية 1"),
            ]),
            ("S2", "Techniques de base", "التقنيات الأساسية", [
                ("Hématologie 1", "علم الدم 1"),
                ("Biochimie clinique 1", "الكيمياء الحيوية السريرية 1"),
                ("Microbiologie 1", "علم الأحياء الدقيقة 1"),
                ("Instrumentation et automates", "الأجهزة والمعدات الآلية"),
                ("Stage d'initiation (4 sem.)", "تدريب تمهيدي (4 أسابيع)"),
            ]),
            ("S3", "Analyses spécialisées", "التحاليل المتخصصة", [
                ("Immunologie et sérologie", "علم المناعة والأمصال"),
                ("Parasitologie-mycologie", "علم الطفيليات والفطريات"),
                ("Hématologie 2 / Biochimie 2", "علم الدم 2 / الكيمياء الحيوية 2"),
                ("Hémostase et transfusion (notions)", "الإرقاء ونقل الدم (مبادئ)"),
                ("Stage en laboratoire (6 sem.)", "تدريب بالمختبر (6 أسابيع)"),
            ]),
            ("S4", "Professionnalisation", "الإدماج المهني", [
                ("Bactériologie médicale et antibiogramme", "علم الجراثيم الطبي والمضادات الحيوية"),
                ("Cytologie et anatomopathologie (notions)", "علم الخلايا والتشريح المرضي (مبادئ)"),
                ("Assurance qualité (ISO 15189)", "ضمان الجودة (ISO 15189)"),
                ("Stage de fin d'études (8 sem.)", "تدريب نهاية الدراسة (8 أسابيع)"),
                ("Projet de fin d'études (PFE)", "مشروع نهاية الدراسة"),
            ]),
        ],
        t_debouches_fr="Laboratoire d'analyses médicales, hôpital, industrie pharmaceutique, agroalimentaire, contrôle qualité, recherche.",
        t_debouches_ar="مختبر التحاليل الطبية، المستشفى، الصناعة الدوائية، الصناعة الغذائية، مراقبة الجودة، البحث.",
        ts_title_fr="Technicien Spécialisé — Biologie Médicale &amp; Contrôle Qualité",
        ts_title_ar="تقني متخصص — البيولوجيا الطبية ومراقبة الجودة",
        ts_options_fr="Options : Biologie clinique · Contrôle qualité agroalimentaire/pharma",
        ts_options_ar="المسالك: البيولوجيا السريرية · مراقبة جودة الصناعات الغذائية/الدوائية",
        ts_sems=[
            ("S5", "Approfondissement", "التعميق", [
                ("Biologie moléculaire appliquée (PCR…)", "البيولوجيا الجزيئية التطبيقية (PCR…)"),
                ("Toxicologie et pharmacologie", "علم السموم والأدوية"),
                ("Module de l'option", "وحدة المسلك"),
                ("Métrologie et validation de méthodes", "القياس والمصادقة على الطرق"),
                ("Anglais scientifique 2", "الإنجليزية العلمية 2"),
            ]),
            ("S6", "Spécialisation & insertion", "التخصص والإدماج", [
                ("Management qualité (ISO 15189 / 22000)", "تدبير الجودة (ISO 15189 / 22000)"),
                ("Gestion d'un plateau technique", "تدبير المنصة التقنية"),
                ("Stage long (12 sem.)", "تدريب طويل (12 أسبوعا)"),
                ("Mémoire professionnel", "بحث مهني"),
            ]),
        ],
        ts_debouches_fr="Technicien référent, responsable qualité labo, superviseur de plateau technique. Poursuite vers Master biologie/biotechnologies.",
        ts_debouches_ar="تقني مرجعي، مسؤول جودة المختبر، مشرف المنصة التقنية. متابعة نحو ماستر البيولوجيا/التكنولوجيا الحيوية.",
        mobility_fr="TOEIC (anglais) → Canada · TEF Canada (français) → Canada",
        mobility_ar="TOEIC (الإنجليزية) ← كندا · TEF Canada (الفرنسية) ← كندا",
        chips=["TOEIC", "TEF Canada"],
    ),
    # ----------------------------------------------------------------
    dict(
        slug="tourisme", photo="reception", color="--tourisme", icon="icon-tourisme",
        name_fr="Accueil, Tourisme &amp; Réception", name_ar="الاستقبال والسياحة",
        tag_fr="L'excellence de l'accueil à Marrakech, capitale mondiale du tourisme : réception, gestion hôtelière, événementiel (MICE) et 3 langues au programme.",
        tag_ar="التميز في الاستقبال بمراكش، عاصمة السياحة العالمية: الاستقبال، التدبير الفندقي، الفعاليات وثلاث لغات في البرنامج.",
        t_title_fr="Technicien — Accueil et Gestion Hôtelière (Réception)", t_title_ar="تقني — الاستقبال والتدبير الفندقي",
        badges=[
            ("icon-cal", "Durée", "المدة", "2 ans (4 semestres) + stages", "سنتان (4 فصول) + تداريب"),
            ("icon-doc", "Accès", "الولوج", "Bac toutes séries, bon niveau langues", "الباكالوريا (جميع الشعب)، مستوى جيد في اللغات"),
            ("icon-plane", "Variante", "البديل", "Module Hôtesse de l'air / Agent d'escale (CCA)", "وحدة مضيفة الطيران / عون المحطة"),
        ],
        t_sems=[
            ("S1", "Bases du service", "أسس الخدمة", [
                ("Techniques d'accueil et relation client", "تقنيات الاستقبال والعلاقة مع الزبون"),
                ("Géographie touristique (Maroc & monde)", "الجغرافيا السياحية (المغرب والعالم)"),
                ("Français professionnel + Anglais 1", "الفرنسية المهنية + الإنجليزية 1"),
                ("Bureautique et logiciels métier (PMS)", "المعلوميات وبرامج المهنة (PMS)"),
                ("Présentation et savoir-être", "الحضور والسلوك المهني"),
            ]),
            ("S2", "Réception & front office", "الاستقبال والمكتب الأمامي", [
                ("Gestion des réservations et front office", "تدبير الحجوزات والمكتب الأمامي"),
                ("3e langue 1 (espagnol/allemand)", "لغة ثالثة 1 (إسبانية/ألمانية)"),
                ("Anglais 2 appliqué au tourisme", "الإنجليزية 2 المطبقة في السياحة"),
                ("Techniques de vente de services", "تقنيات بيع الخدمات"),
                ("Stage d'immersion (4 sem.)", "تدريب اندماجي (4 أسابيع)"),
            ]),
            ("S3", "Gestion opérationnelle", "التدبير العملياتي", [
                ("Yield management et facturation", "تدبير العائدات والفوترة"),
                ("Organisation d'événements (MICE)", "تنظيم الفعاليات (MICE)"),
                ("Gestion des réclamations et qualité", "تدبير الشكايات والجودة"),
                ("3e langue 2", "لغة ثالثة 2"),
                ("Stage en réception (6 sem.)", "تدريب بالاستقبال (6 أسابيع)"),
            ]),
            ("S4", "Professionnalisation", "الإدماج المهني", [
                ("Management d'une équipe d'accueil", "تدبير فريق الاستقبال"),
                ("Marketing digital touristique (e-réputation)", "التسويق الرقمي السياحي (السمعة الرقمية)"),
                ("Option : Cabin Crew Attestation / Agent d'escale", "اختياري: شهادة طاقم الطائرة / عون المحطة"),
                ("Stage de fin d'études (8 sem.)", "تدريب نهاية الدراسة (8 أسابيع)"),
                ("Projet de fin d'études (PFE)", "مشروع نهاية الدراسة"),
            ]),
        ],
        t_debouches_fr="Réceptionniste, chef de réception junior, hôte(sse) d'accueil (hôtel, événementiel, entreprise), agent d'escale, hôtesse de l'air / steward (module CCA).",
        t_debouches_ar="موظف استقبال، رئيس استقبال مبتدئ، مضيف(ة) استقبال (فندق، فعاليات، شركة)، عون محطة، مضيف(ة) طيران (وحدة CCA).",
        ts_title_fr="Technicien Spécialisé — Management de l'Accueil &amp; du Tourisme",
        ts_title_ar="تقني متخصص — تدبير الاستقبال والسياحة",
        ts_options_fr="Options : Management hôtelier · Tourisme &amp; événementiel (MICE)",
        ts_options_ar="المسالك: التدبير الفندقي · السياحة والفعاليات (MICE)",
        ts_sems=[
            ("S5", "Approfondissement", "التعميق", [
                ("Management des opérations hôtelières", "تدبير العمليات الفندقية"),
                ("Revenue management avancé", "تدبير العائدات المتقدم"),
                ("Communication digitale et e-réputation", "التواصل الرقمي والسمعة الرقمية"),
                ("Anglais & 3e langue avancés", "الإنجليزية واللغة الثالثة (متقدم)"),
                ("Droit du tourisme et de l'hôtellerie", "قانون السياحة والفندقة"),
            ]),
            ("S6", "Spécialisation & insertion", "التخصص والإدماج", [
                ("Gestion de projet événementiel (MICE)", "تدبير مشروع الفعاليات (MICE)"),
                ("Entrepreneuriat touristique", "المقاولة السياحية"),
                ("Stage long (12 sem.)", "تدريب طويل (12 أسبوعا)"),
                ("Mémoire professionnel", "بحث مهني"),
            ]),
        ],
        ts_debouches_fr="Chef de réception, responsable accueil / relation client, coordinateur événementiel, assistant manager hôtelier. Poursuite vers école hôtelière (Bac+5).",
        ts_debouches_ar="رئيس استقبال، مسؤول الاستقبال/العلاقة مع الزبون، منسق الفعاليات، مساعد مدير فندقي. متابعة نحو مدرسة فندقية (باك+5).",
        mobility_fr="TOEIC (anglais) → Canada · TEF Canada (français) → Canada",
        mobility_ar="TOEIC (الإنجليزية) ← كندا · TEF Canada (الفرنسية) ← كندا",
        chips=["TOEIC", "TEF Canada"],
    ),
    # ----------------------------------------------------------------
    dict(
        slug="digital", photo="code", color="--digital", icon="icon-digital",
        name_fr="Digital &amp; Intelligence Artificielle", name_ar="الرقمنة والذكاء الاصطناعي",
        tag_fr="Le métier le plus transversal : développement informatique puis Data & IA — tous les secteurs recrutent, le télétravail ouvre le monde.",
        tag_ar="المهنة الأكثر شمولية: تطوير المعلوميات ثم البيانات والذكاء الاصطناعي — جميع القطاعات توظف، والعمل عن بعد يفتح العالم.",
        t_title_fr="Technicien — Développement Informatique (TDI)", t_title_ar="تقني — تطوير المعلوميات",
        badges=[
            ("icon-cal", "Durée", "المدة", "2 ans (4 semestres) + stages", "سنتان (4 فصول) + تداريب"),
            ("icon-doc", "Accès", "الولوج", "Bac (scientifique/technique), test logique", "الباكالوريا (علمي/تقني)، اختبار منطقي"),
            ("icon-digital", "Atout", "المزية", "Le plus transversal — tous secteurs, remote", "الأكثر شمولية — جميع القطاعات، عن بعد"),
        ],
        t_sems=[
            ("S1", "Fondamentaux", "الأساسيات", [
                ("Algorithmique et logique de programmation", "الخوارزميات ومنطق البرمجة"),
                ("Programmation structurée (Python/C)", "البرمجة المهيكلة (Python/C)"),
                ("Systèmes d'exploitation et Linux", "أنظمة التشغيل ولينكس"),
                ("Bases de données relationnelles (SQL)", "قواعد البيانات العلائقية (SQL)"),
                ("Anglais technique 1 / Maths", "الإنجليزية التقنية 1 / الرياضيات"),
            ]),
            ("S2", "Développement", "التطوير", [
                ("Programmation orientée objet (Java/Python)", "البرمجة الكائنية (Java/Python)"),
                ("Développement web front-end (HTML/CSS/JS)", "تطوير الواجهة الأمامية (HTML/CSS/JS)"),
                ("Conception de BDD (MERISE/UML)", "تصميم قواعد البيانات (MERISE/UML)"),
                ("Méthodologie projet (Git, agile)", "منهجية المشروع (Git، agile)"),
                ("Stage d'initiation (4 sem.)", "تدريب تمهيدي (4 أسابيع)"),
            ]),
            ("S3", "Applications", "التطبيقات", [
                ("Développement back-end (Node/PHP/framework)", "تطوير الواجهة الخلفية (Node/PHP)"),
                ("Développement mobile (notions)", "تطوير تطبيقات الهاتف (مبادئ)"),
                ("API REST et intégration", "واجهات API REST والدمج"),
                ("Sécurité applicative de base", "أمن التطبيقات الأساسي"),
                ("Stage en entreprise (6 sem.)", "تدريب بالمقاولة (6 أسابيع)"),
            ]),
            ("S4", "Professionnalisation", "الإدماج المهني", [
                ("Frameworks modernes (React/Next, Django…)", "أطر العمل الحديثة (React/Next، Django…)"),
                ("Déploiement et cloud (DevOps, conteneurs)", "النشر والسحابة (DevOps، الحاويات)"),
                ("Introduction à la data (manipulation, viz)", "مدخل إلى البيانات (المعالجة، التمثيل)"),
                ("Stage de fin d'études (8 sem.)", "تدريب نهاية الدراسة (8 أسابيع)"),
                ("PFE : application complète", "مشروع: تطبيق متكامل"),
            ]),
        ],
        t_debouches_fr="Développeur web/mobile junior, intégrateur, technicien d'applications, support technique. Métier transversal, télétravail possible.",
        t_debouches_ar="مطور ويب/هاتف مبتدئ، مدمج، تقني التطبيقات، الدعم التقني. مهنة شاملة مع إمكانية العمل عن بعد.",
        ts_title_fr="Technicien Spécialisé — Data &amp; Intelligence Artificielle",
        ts_title_ar="تقني متخصص — البيانات والذكاء الاصطناعي",
        ts_options_fr="Options : Data Science · Développement IA appliquée",
        ts_options_ar="المسالك: علم البيانات · تطوير الذكاء الاصطناعي التطبيقي",
        ts_sems=[
            ("S5", "Approfondissement", "التعميق", [
                ("Mathématiques pour la data (stats, algèbre)", "رياضيات البيانات (إحصاء، جبر)"),
                ("Python avancé (Pandas, NumPy)", "Python المتقدمة (Pandas, NumPy)"),
                ("Machine Learning : fondamentaux", "تعلّم الآلة: الأساسيات"),
                ("BDD NoSQL et Big Data (Spark, notions)", "قواعد NoSQL والبيانات الضخمة (Spark)"),
                ("Business Intelligence (Power BI)", "ذكاء الأعمال (Power BI)"),
            ]),
            ("S6", "Spécialisation & insertion", "التخصص والإدماج", [
                ("Deep Learning et réseaux de neurones", "التعلم العميق والشبكات العصبية"),
                ("IA appliquée (NLP, vision, IA générative)", "الذكاء الاصطناعي التطبيقي (NLP، الرؤية، التوليدي)"),
                ("Cloud et MLOps (déploiement de modèles)", "السحابة وMLOps (نشر النماذج)"),
                ("Stage long (12 sem.)", "تدريب طويل (12 أسبوعا)"),
                ("Projet / Mémoire (cas réel)", "مشروع/بحث (حالة واقعية)"),
            ]),
        ],
        ts_debouches_fr="Data analyst, développeur IA junior, assistant data scientist, ingénieur d'intégration. Poursuite vers cycle ingénieur ou Master IA.",
        ts_debouches_ar="محلل بيانات، مطور ذكاء اصطناعي مبتدئ، مساعد عالم بيانات، مهندس دمج. متابعة نحو سلك المهندس أو ماستر الذكاء الاصطناعي.",
        mobility_fr="TOEIC (anglais) → Canada · TEF Canada (français) → Canada",
        mobility_ar="TOEIC (الإنجليزية) ← كندا · TEF Canada (الفرنسية) ← كندا",
        chips=["TOEIC", "TEF Canada"],
    ),
]

SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
    <g id="icon-sante"><path d="M12 3v18M3 12h18" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" fill="none"/></g>
    <g id="icon-labo"><path d="M9.5 3h5M10.5 3v6.2L5.4 18a2.4 2.4 0 0 0 2.1 3.5h9a2.4 2.4 0 0 0 2.1-3.5L13.5 9.2V3M8 15.5h8" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>
    <g id="icon-tourisme"><path d="M12 2.8l2.5 5.6 6.1.6-4.6 4.1 1.3 6-5.3-3.1-5.3 3.1 1.3-6L3.4 9l6.1-.6z" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" fill="none"/></g>
    <g id="icon-digital"><rect x="7" y="7" width="10" height="10" rx="2" stroke="currentColor" stroke-width="1.9" fill="none"/><path d="M9.5 7V3.5M14.5 7V3.5M9.5 20.5V17M14.5 20.5V17M7 9.5H3.5M7 14.5H3.5M20.5 9.5H17M20.5 14.5H17" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></g>
    <g id="icon-plane"><path d="M10.5 13.5L3 11l1.5-1.5 5.5.5 5-5.5c.6-.6 1.7-.6 2.3 0 .6.6.6 1.7 0 2.3l-5.5 5 .5 5.5L10.8 19l-2.5-7.5z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" fill="none"/></g>
    <g id="icon-cert"><circle cx="12" cy="9" r="5.5" stroke="currentColor" stroke-width="1.8" fill="none"/><path d="M9 13.5L7.5 21l4.5-2.5L16.5 21 15 13.5M10 9l1.5 1.5L14.5 7.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>
    <g id="icon-cal"><rect x="3.5" y="5" width="17" height="16" rx="2.5" stroke="currentColor" stroke-width="1.8" fill="none"/><path d="M3.5 10h17M8 2.8V6.5M16 2.8V6.5M8 14h2.5M13.5 14H16M8 17.5h2.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></g>
    <g id="icon-doc"><path d="M6 2.8h8l4.2 4.2v13a1.5 1.5 0 0 1-1.5 1.5H6a1.5 1.5 0 0 1-1.5-1.5V4.3A1.5 1.5 0 0 1 6 2.8z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" fill="none"/><path d="M14 3v4.5h4.5M8.5 12.5h7M8.5 16h7" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></g>
    <g id="icon-arrow"><path d="M4 12h16m-6-6 6 6-6 6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>
    <g id="icon-chev"><path d="M6 9l6 6 6-6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>
    <g id="icon-check"><path d="M4 12.5l5 5L20 6.5" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>
    <g id="icon-download"><path d="M12 3.5v12m0 0 4.5-4.5M12 15.5 7.5 11M4.5 19h15" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>
    <g id="icon-shield"><path d="M12 2.8l7.5 3v6c0 5-3.2 8.2-7.5 9.7C7.7 20 4.5 16.8 4.5 11.8v-6z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" fill="none"/><path d="M9 11.8l2.2 2.2L15.5 9.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>
    <g id="icon-briefcase"><rect x="3" y="7.5" width="18" height="13" rx="2" stroke="currentColor" stroke-width="1.8" fill="none"/><path d="M8.5 7.5V5.6A1.6 1.6 0 0 1 10.1 4h3.8a1.6 1.6 0 0 1 1.6 1.6v1.9M3 12.5h18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" fill="none"/></g>
    <g id="icon-wa"><path d="M12 2.5A9.5 9.5 0 0 0 3.8 16.8L2.5 21.5l4.8-1.25A9.5 9.5 0 1 0 12 2.5zm4.6 13.2c-.25.7-1.25 1.3-2 1.4-.55.1-1.25.15-3.6-.75-3-1.2-4.95-4.25-5.1-4.45-.15-.2-1.2-1.6-1.2-3.1s.75-2.2 1.05-2.5c.25-.3.6-.4.8-.4h.6c.2 0 .45-.05.7.55.25.6.85 2.1.9 2.25.05.15.1.3 0 .5s-.15.3-.3.5l-.45.5c-.15.15-.3.3-.15.6.15.3.75 1.25 1.6 2 1.1 1 2 1.3 2.3 1.45.3.15.5.1.65-.05.2-.2.75-.85.95-1.15.2-.3.4-.25.65-.15s1.7.8 2 .95c.3.15.5.2.55.3.1.2.1.7-.15 1.4z" fill="currentColor"/></g>
  </defs>
</svg>"""


def header(active):
    def cur(name):
        return " current" if name == active else ""
    return f"""<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="../index.html">
      <span class="brand-mark">ESMM</span>
      <span>
        <span class="brand-name">ESMM</span>
        <span class="brand-sub" data-fr>École Supérieure des Métiers de Marrakech</span><span class="brand-sub" data-ar>المدرسة العليا للمهن بمراكش</span>
      </span>
    </a>
    <nav aria-label="Navigation principale">
      <ul class="main-nav">
        <li><a class="top-link" href="../index.html"><span data-fr>Accueil</span><span data-ar>الرئيسية</span></a></li>
        <li><a class="top-link" href="../ecole.html"><span data-fr>L'École</span><span data-ar>المدرسة</span></a></li>
        <li>
          <a class="top-link current" href="../index.html#filieres"><span data-fr>Filières ▾</span><span data-ar>الشعب ▾</span></a>
          <div class="dropdown">
            <a href="sante.html"><span class="dot" style="background:var(--sante)"></span><span data-fr>Soins Infirmiers</span><span data-ar>العلوم التمريضية</span></a>
            <a href="laboratoire.html"><span class="dot" style="background:var(--labo)"></span><span data-fr>Analyses Biomédicales</span><span data-ar>التحاليل الطبية</span></a>
            <a href="tourisme.html"><span class="dot" style="background:var(--tourisme)"></span><span data-fr>Accueil, Tourisme &amp; Réception</span><span data-ar>الاستقبال والسياحة</span></a>
            <a href="digital.html"><span class="dot" style="background:var(--digital)"></span><span data-fr>Digital &amp; IA</span><span data-ar>الرقمنة والذكاء الاصطناعي</span></a>
          </div>
        </li>
        <li><a class="top-link" href="../international.html"><span data-fr>International</span><span data-ar>البعد الدولي</span></a></li>
        <li><a class="top-link" href="../admissions.html"><span data-fr>Admissions</span><span data-ar>الولوج</span></a></li>
        <li><a class="top-link" href="../contact.html"><span data-fr>Contact</span><span data-ar>اتصل بنا</span></a></li>
      </ul>
    </nav>
    <div class="header-actions">
      <div class="lang-switch" role="group" aria-label="Langue / اللغة">
        <button type="button" data-lang="fr">FR</button>
        <button type="button" data-lang="ar">ع</button>
      </div>
      <a class="btn btn-primary btn-sm nav-cta" href="../admissions.html#preinscription"><span data-fr>Candidater</span><span data-ar>سجّل الآن</span></a>
      <button class="burger" aria-label="Menu" aria-expanded="false"><span></span></button>
    </div>
  </div>
  <nav class="mobile-nav" aria-label="Menu mobile">
    <a href="../index.html"><span data-fr>Accueil</span><span data-ar>الرئيسية</span></a>
    <a href="../ecole.html"><span data-fr>L'École</span><span data-ar>المدرسة</span></a>
    <a href="sante.html" class="sub"><span data-fr>• Soins Infirmiers</span><span data-ar>• العلوم التمريضية</span></a>
    <a href="laboratoire.html" class="sub"><span data-fr>• Analyses Biomédicales</span><span data-ar>• التحاليل الطبية</span></a>
    <a href="tourisme.html" class="sub"><span data-fr>• Accueil, Tourisme &amp; Réception</span><span data-ar>• الاستقبال والسياحة</span></a>
    <a href="digital.html" class="sub"><span data-fr>• Digital &amp; IA</span><span data-ar>• الرقمنة والذكاء الاصطناعي</span></a>
    <a href="../international.html"><span data-fr>International</span><span data-ar>البعد الدولي</span></a>
    <a href="../admissions.html"><span data-fr>Admissions</span><span data-ar>الولوج</span></a>
    <a href="../contact.html"><span data-fr>Contact</span><span data-ar>اتصل بنا</span></a>
    <a class="btn btn-primary" href="../admissions.html#preinscription"><span data-fr>Candidater en ligne</span><span data-ar>التسجيل عبر الإنترنت</span></a>
  </nav>
</header>"""


FOOTER = """<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <a class="brand" href="../index.html">
          <span class="brand-mark">ESMM</span>
          <span><span class="brand-name" style="color:#fff">ESMM</span>
          <span class="brand-sub" data-fr>École Supérieure des Métiers de Marrakech</span><span class="brand-sub" data-ar>المدرسة العليا للمهن بمراكش</span></span>
        </a>
        <p><span data-fr>Formation professionnelle Bac+2 à Marrakech : Technicien &amp; Technicien Spécialisé, certifications internationales et mobilité vers l'Allemagne et le Canada.</span>
        <span data-ar>تكوين مهني باك+2 بمراكش: تقني وتقني متخصص، شهادات دولية وتنقل نحو ألمانيا وكندا.</span></p>
      </div>
      <div>
        <h4><span data-fr>Filières</span><span data-ar>الشعب</span></h4>
        <ul class="footer-links">
          <li><a href="sante.html"><span data-fr>Soins Infirmiers</span><span data-ar>العلوم التمريضية</span></a></li>
          <li><a href="laboratoire.html"><span data-fr>Analyses Biomédicales</span><span data-ar>التحاليل الطبية</span></a></li>
          <li><a href="tourisme.html"><span data-fr>Accueil &amp; Tourisme</span><span data-ar>الاستقبال والسياحة</span></a></li>
          <li><a href="digital.html"><span data-fr>Digital &amp; IA</span><span data-ar>الرقمنة والذكاء الاصطناعي</span></a></li>
        </ul>
      </div>
      <div>
        <h4><span data-fr>Liens utiles</span><span data-ar>روابط مفيدة</span></h4>
        <ul class="footer-links">
          <li><a href="../ecole.html"><span data-fr>L'École</span><span data-ar>المدرسة</span></a></li>
          <li><a href="../international.html"><span data-fr>International</span><span data-ar>البعد الدولي</span></a></li>
          <li><a href="../admissions.html"><span data-fr>Admissions &amp; frais</span><span data-ar>الولوج والرسوم</span></a></li>
          <li><a href="../contact.html"><span data-fr>Contact</span><span data-ar>اتصل بنا</span></a></li>
        </ul>
      </div>
      <div>
        <h4><span data-fr>Newsletter</span><span data-ar>النشرة الإخبارية</span></h4>
        <p style="font-size:.84rem"><span data-fr>Portes ouvertes, dates limites, actualités : restez informé·e.</span>
        <span data-ar>أبواب مفتوحة، آجال، أخبار: ابق على اطلاع.</span></p>
        <form class="newsletter-form" novalidate>
          <input type="email" placeholder="votre@email.com" aria-label="E-mail" required>
          <button class="btn btn-primary btn-sm" type="submit"><span data-fr>OK</span><span data-ar>أرسل</span></button>
        </form>
        <p class="newsletter-msg"><span data-fr>✓ Merci ! Vous êtes inscrit·e à la newsletter.</span><span data-ar>✓ شكرا! تم تسجيلك في النشرة الإخبارية.</span></p>
      </div>
    </div>
    <div class="footer-bottom">
      <span><span data-fr>© 2026 ESMM — École Supérieure des Métiers de Marrakech. Tous droits réservés.</span>
      <span data-ar>© 2026 ESMM — المدرسة العليا للمهن بمراكش. جميع الحقوق محفوظة.</span></span>
      <span class="legal-links">
        <a href="../mentions-legales.html"><span data-fr>Mentions légales</span><span data-ar>إشعارات قانونية</span></a>
        <a href="../mentions-legales.html#confidentialite"><span data-fr>Confidentialité (loi 09-08)</span><span data-ar>الخصوصية (قانون 09-08)</span></a>
        <a href="../mentions-legales.html#cookies"><span data-fr>Cookies</span><span data-ar>ملفات تعريف الارتباط</span></a>
      </span>
    </div>
  </div>
</footer>"""


def semesters_html(sems):
    out = []
    for i, (badge, title_fr, title_ar, modules) in enumerate(sems):
        lis = "\n".join(
            f'          <li><span data-fr>{fr}</span><span data-ar>{ar}</span></li>'
            for fr, ar in modules
        )
        open_cls = " open" if i == 0 else ""
        expanded = "true" if i == 0 else "false"
        style = ' style="max-height:600px"' if i == 0 else ""
        out.append(f"""    <div class="acc-item{open_cls}">
      <button class="acc-head" type="button" aria-expanded="{expanded}">
        <span class="sem-badge">{badge}</span>
        <span class="title"><span data-fr>Semestre {badge[1]} — {title_fr}</span><span data-ar>الفصل {badge[1]} — {title_ar}</span></span>
        <svg class="chev" viewBox="0 0 24 24"><use href="#icon-chev"/></svg>
      </button>
      <div class="acc-body"{style}><div class="acc-body-in">
        <ul>
{lis}
        </ul>
      </div></div>
    </div>""")
    return "\n".join(out)


def page(f):
    badges_html = "\n".join(f"""      <div class="info-badge">
        <svg viewBox="0 0 24 24"><use href="#{icon}"/></svg>
        <div><b><span data-fr>{lfr}</span><span data-ar>{lar}</span></b>
        <span><span data-fr>{vfr}</span><span data-ar>{var}</span></span></div>
      </div>""" for icon, lfr, lar, vfr, var in f["badges"])
    chips_html = "".join(f'<span class="chip">{c}</span>' for c in f["chips"])

    return f"""<!DOCTYPE html>
<html lang="fr" dir="ltr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{f["name_fr"].replace("&amp;", "&")} — ESMM Marrakech</title>
<meta name="description" content="Filière {f["name_fr"].replace("&amp;", "&")} à l'ESMM Marrakech : cycles Technicien et Technicien Spécialisé (Bac+2), programme détaillé par semestre, débouchés et mobilité internationale.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230D2B3E'/%3E%3Ctext x='32' y='42' font-family='Arial' font-size='24' font-weight='bold' fill='%23E8A13A' text-anchor='middle'%3EE%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700;800&family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/css/style.css">
</head>
<body style="--fc:var({f["color"]})">
<a class="skip-link" href="#main"><span data-fr>Aller au contenu</span><span data-ar>الانتقال إلى المحتوى</span></a>
{SPRITE}
{header(f["slug"])}

<main id="main">

<section class="page-hero tinted has-photo" style="--fc:var({f["color"]});--hero-img:url('../assets/img/{f["photo"]}.webp')">
  <div class="container">
    <p class="crumbs"><a href="../index.html"><span data-fr>Accueil</span><span data-ar>الرئيسية</span></a> / <span data-fr>Filières</span><span data-ar>الشعب</span> / <span data-fr>{f["name_fr"]}</span><span data-ar>{f["name_ar"]}</span></p>
    <div class="hero-icon"><svg viewBox="0 0 24 24"><use href="#{f["icon"]}"/></svg></div>
    <h1><span data-fr>{f["name_fr"]}</span><span data-ar>{f["name_ar"]}</span></h1>
    <p class="sub"><span data-fr>{f["tag_fr"]}</span><span data-ar>{f["tag_ar"]}</span></p>
    <div class="hero-ctas" style="position:relative;z-index:1">
      <a class="btn btn-primary" href="../admissions.html#preinscription"><span data-fr>Candidater à cette filière</span><span data-ar>سجّل في هذه الشعبة</span></a>
      <a class="btn btn-outline" href="../assets/brochure-esmm.pdf" download>
        <svg viewBox="0 0 24 24"><use href="#icon-download"/></svg>
        <span data-fr>Brochure PDF (FR/AR)</span><span data-ar>الدليل PDF (فر/عر)</span>
      </a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="level-tabs" role="tablist">
      <button class="level-tab active" type="button" role="tab" aria-selected="true" data-target="panel-t"><span data-fr>Technicien (Bac+2)</span><span data-ar>تقني (باك+2)</span></button>
      <button class="level-tab" type="button" role="tab" aria-selected="false" data-target="panel-ts"><span data-fr>Technicien Spécialisé (Bac+2)</span><span data-ar>تقني متخصص (باك+2)</span></button>
    </div>

    <!-- =============== TECHNICIEN =============== -->
    <div class="tab-panel active" id="panel-t" role="tabpanel">
      <h2 style="font-size:1.4rem"><span data-fr>{f["t_title_fr"]}</span><span data-ar>{f["t_title_ar"]}</span></h2>
      <div class="info-badges">
{badges_html}
      </div>
      <div class="sem-acc">
{semesters_html(f["t_sems"])}
      </div>
      <div class="outcome-box">
        <h4><svg viewBox="0 0 24 24"><use href="#icon-briefcase"/></svg><span data-fr>Débouchés professionnels</span><span data-ar>آفاق الشغل</span></h4>
        <p><span data-fr>{f["t_debouches_fr"]}</span><span data-ar>{f["t_debouches_ar"]}</span></p>
      </div>
    </div>

    <!-- =============== TECHNICIEN SPÉCIALISÉ =============== -->
    <div class="tab-panel" id="panel-ts" role="tabpanel">
      <h2 style="font-size:1.4rem"><span data-fr>{f["ts_title_fr"]}</span><span data-ar>{f["ts_title_ar"]}</span></h2>
      <p style="color:var(--muted);margin:10px 0 24px;font-weight:600">
        <span data-fr>{f["ts_options_fr"]}</span><span data-ar>{f["ts_options_ar"]}</span></p>
      <div class="sem-acc">
{semesters_html(f["ts_sems"])}
      </div>
      <div class="outcome-box">
        <h4><svg viewBox="0 0 24 24"><use href="#icon-briefcase"/></svg><span data-fr>Débouchés professionnels</span><span data-ar>آفاق الشغل</span></h4>
        <p><span data-fr>{f["ts_debouches_fr"]}</span><span data-ar>{f["ts_debouches_ar"]}</span></p>
      </div>
    </div>

    <!-- =============== MOBILITÉ =============== -->
    <div class="mobility-strip">
      <div>
        <h3><svg viewBox="0 0 24 24"><use href="#icon-plane"/></svg>
        <span data-fr>Mobilité internationale &amp; certifications</span><span data-ar>التنقل الدولي والشهادات</span></h3>
        <p style="color:rgba(255,255,255,.75);font-size:.88rem;margin-top:8px">
          <span data-fr>{f["mobility_fr"]}</span><span data-ar>{f["mobility_ar"]}</span></p>
        <div class="cert-chips">{chips_html}</div>
      </div>
      <a class="btn btn-primary" href="../international.html"><span data-fr>En savoir plus</span><span data-ar>اعرف المزيد</span></a>
    </div>

    <div class="mt-4" style="text-align:center">
      <a class="btn btn-dark" href="../admissions.html#preinscription">
        <span data-fr>Candidater à cette filière</span><span data-ar>سجّل في هذه الشعبة</span>
        <svg class="arrow" viewBox="0 0 24 24"><use href="#icon-arrow"/></svg></a>
    </div>
  </div>
</section>

</main>

{FOOTER}

<a class="wa-float" href="https://wa.me/212600000000" target="_blank" rel="noopener" aria-label="WhatsApp">
  <svg viewBox="0 0 24 24"><use href="#icon-wa"/></svg>
</a>

<div class="cookie-banner" id="cookie-banner" role="dialog" aria-label="Cookies">
  <div class="container cookie-inner">
    <p><span data-fr>Ce site utilise des cookies de mesure d'audience dans le respect de la loi marocaine 09-08 relative à la protection des données personnelles. Vous pouvez accepter ou refuser.</span>
    <span data-ar>يستخدم هذا الموقع ملفات تعريف الارتباط لقياس الجمهور وفقا للقانون المغربي 09-08 المتعلق بحماية المعطيات الشخصية. يمكنك القبول أو الرفض.</span></p>
    <div class="actions">
      <button class="btn btn-sm btn-outline" data-consent="refused" type="button"><span data-fr>Refuser</span><span data-ar>رفض</span></button>
      <button class="btn btn-sm btn-primary" data-consent="accepted" type="button"><span data-fr>Accepter</span><span data-ar>قبول</span></button>
    </div>
  </div>
</div>

<script src="../assets/js/main.js"></script>
</body>
</html>
"""


def main():
    outdir = os.path.join(ROOT, "filieres")
    os.makedirs(outdir, exist_ok=True)
    for f in FILIERES:
        path = os.path.join(outdir, f["slug"] + ".html")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(page(f))
        print("✓", os.path.relpath(path, ROOT))


if __name__ == "__main__":
    main()
