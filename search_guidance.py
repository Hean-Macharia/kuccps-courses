"""Editorial guidance for public pages. Keep answers aligned with cited sources.

Search terms are topics from student queries, not claimed search volumes.
Programme decisions always come from the existing assessment engine.
"""

KUCCPS = ('KUCCPS placement guidance', 'https://kuccps.ac.ke/Placem')
FAQ = ('KUCCPS frequently asked questions', 'https://kuccps.ac.ke/frequently-asked-questions')
PORTAL = ('KUCCPS student portal', 'https://students.kuccps.ac.ke/')
KMTC = ('KMTC academic programmes', 'https://kmtc.ac.ke/study/academic-programmes')
HEF = ('Higher Education Financing', 'https://www.hef.co.ke/')

PATHWAY_HELP = {
    'degree': {
        'title': 'University degree course questions',
        'questions': [
            ('What grades do I need for a degree in Kenya?',
             'KUCCPS lists C+ and above as the general mean-grade threshold for degree placement. A particular programme can also require specific subject grades. Check the current listing for the institution and programme you want.'),
            ('Why do I need cluster points?',
             'Degree programmes use subject combinations and weighted cluster points in competitive placement. Your mean grade alone does not show whether you meet every programme requirement. Enter the weighted points requested by the checker.'),
            ('Does a degree match guarantee placement?',
             'No. Meeting minimum requirements lets you compare options, but placement also depends on competition and available places. Check the current KUCCPS notice before applying.'),
        ],
        'guide': ('Read the cluster points guide', '/guides/cluster-points-explained'),
        'source': FAQ,
    },
    'diploma': {
        'title': 'Diploma courses and KCSE grades',
        'questions': [
            ('Can I check diploma courses with a C or C-?',
             'KUCCPS lists C and C- for diploma or Level 6 pathways. The programme may require particular subjects as well. Enter your actual mean and subject grades to compare the available records.'),
            ('Do all diploma programmes have the same requirements?',
             'No. A technical programme may specify different subjects from a business or education programme. Check the exact course and institution, including any additional conditions in the current listing.'),
            ('Do I enter cluster points for a diploma?',
             'This Diploma checker asks for your overall grade and subject grades. Use the Degree checker if you want to assess a degree pathway that requests weighted points.'),
        ],
        'guide': ('Read the diploma courses guide', '/guides/diploma-courses-kenya'),
        'source': KUCCPS,
    },
    'certificate': {
        'title': 'Certificate course entry questions',
        'questions': [
            ('What KCSE grade is used for certificate courses?',
             'KUCCPS lists D+ and D for certificate or Level 5 pathways. Individual programmes may have additional subject requirements. Check the exact programme and intake before applying.'),
            ('How is a certificate different from a diploma?',
             'They are different qualification levels. When comparing them, check the awarding body, entry conditions and progression arrangements. A certificate does not automatically guarantee a diploma place.'),
            ('What should I enter in the certificate checker?',
             'Enter the mean grade and the subject grades requested on the form. The results compare those details with available programme records.'),
        ],
        'guide': ('Read the certificate requirements guide', '/guides/certificate-courses-requirements'),
        'source': KUCCPS,
    },
    'artisan': {
        'title': 'Artisan and vocational course questions',
        'questions': [
            ('What KCSE grades are listed for artisan courses?',
             'KUCCPS lists D- and E for artisan or Level 4 pathways. Check the current listing for the trade and institution because specific conditions can differ.'),
            ('How do I compare artisan training options?',
             'Compare the trade, campus, practical facilities, awarding body and assessment arrangements. Ask the institution about fees and the current intake before committing.'),
            ('Can I move from artisan to a higher qualification?',
             'Progression depends on the qualification and the receiving institution. Ask about recognised entry routes and any additional assessment; a place is not automatic.'),
        ],
        'guide': ('Read the artisan training guide', '/guides/artisan-courses-kenya'),
        'source': KUCCPS,
    },
    'kmtc': {
        'title': 'KMTC course and admission questions',
        'questions': [
            ('What grades do KMTC courses require?',
             'KMTC publishes different entry requirements for certificate, diploma and other programmes. Relevant subject grades matter. Read the current programme advertisement for the exact course and campus.'),
            ('Does every KMTC campus offer the same courses?',
             'Do not assume a programme is available at every campus. Check the advertised programme, campus and intake with KMTC before making an application.'),
            ('What do I enter in the KMTC checker?',
             'Enter your overall KCSE grade and the subject grades requested. The checker provides guidance from its available records; KMTC and KUCCPS publish the official application instructions.'),
        ],
        'guide': ('Read the KMTC admissions guide', '/guides/kmtc-courses-admission'),
        'source': KMTC,
    },
    'ttc': {
        'title': 'Teacher training college questions',
        'questions': [
            ('What should I check for a TTC programme?',
             'Identify the teaching programme and qualification first. Check its current mean-grade and subject requirements in the published notice, since teacher-training pathways can differ.'),
            ('Are primary and secondary teacher training the same?',
             'They prepare students for different teaching roles. Compare the programme title, subjects, teaching practice and entry conditions with the institution before choosing.'),
            ('Do I need cluster points for the TTC checker?',
             'This Teacher Training checker asks for your overall and subject grades. The Degree checker separately requests weighted points for the degree assessment.'),
        ],
        'guide': ('Read the teacher training guide', '/guides/ttc-teacher-training-courses'),
        'source': KUCCPS,
    },
}

# Additional context for the existing guide articles, distinct from checker help.
GUIDE_SECTIONS = {
    'kuccps_check': [
        ('Compare the same programme at different institutions', 'Write down the programme code, institution and campus for each option. Similar names can hide different subject requirements. Check each listing separately and keep the current notice beside your shortlist.'),
            ('Read an eligibility match', 'A match in KUCCPS Courses Checker is a comparison with available records. It does not reserve a place or submit a choice. Confirm the current requirements and application window before using the official application channel.'),
    ],
    'cluster_points': [
        ('What do cluster 1 and cluster 2 mean?', 'Cluster labels can refer to subject groupings in a programme listing. A label alone does not tell you which course you qualify for. Find the exact programme and compare the required subjects and its published cut-off.'),
        ('Is 48 points enough for a degree?', 'A score such as 48 cannot establish eligibility on its own. Compare the relevant weighted points with the cut-off for the exact programme and institution, then check the required subjects. Cut-offs can change between placement cycles.'),
        ('Weighted points versus mean grade', 'Your KCSE mean grade summarises overall performance. KUCCPS weighted cluster points relate performance in the required subject combination to the examination cohort. A programme cut-off reflects competitive placement and is a different figure.'),
    ],
    'kcse_admission': [
        ('Mean grade is only the first check', 'Start with the general level requirement, then read the subject conditions for the exact programme. A student can meet a mean-grade threshold and still miss a required subject grade.'),
        ('Compare requirements across levels', 'KUCCPS lists different general thresholds for degree, diploma, certificate and artisan pathways. These do not replace programme-specific requirements. Use the current listing when comparing institutions.'),
    ],
    'diploma_courses': [
        ('Choosing between diploma options', 'Compare programme codes, subject requirements, campus and awarding body. For practical courses, ask about training facilities and assessment. Check the current intake before relying on an older list.'),
        ('Can a diploma lead to further study?', 'Some institutions accept relevant diploma qualifications for further study. Ask the receiving institution about recognition, grades and any credit-transfer rules. Progression is assessed individually.'),
    ],
    'certificate_courses': [
        ('Check the award and assessment', 'A course title alone may not identify the qualification. Ask which body awards the certificate, how practical work is assessed and whether the award is recognised for your intended next step.'),
        ('Compare certificate and artisan pathways', 'Check the published level and subject requirements for each option. Compare the trade or field, training arrangements and progression routes with the institution.'),
    ],
    'artisan_courses': [
        ('Questions to ask a training centre', 'Ask which practical skills are taught, where workshop sessions take place and how the qualification is assessed. Confirm the awarding body and any costs directly with the centre.'),
        ('Before choosing a trade', 'Compare the exact trade and campus in the current listing. Similar names can describe different programmes. Keep a shortlist of centres and check their intake instructions.'),
    ],
    'kmtc_courses': [
        ('Certificate, diploma and upgrading', 'KMTC distinguishes certificate and diploma programmes from upgrading and higher diploma routes. Upgrading can require an existing qualification or experience. Read the advertisement for the route you intend to use.'),
        ('How to verify a KMTC intake', 'Open the current KMTC academic programme information and advertisement. Check the course name, campus, entry subjects and application instructions. Confirm whether the advertised route uses KUCCPS or the KMTC admissions portal.'),
    ],
    'ttc_courses': [
        ('Check the teaching pathway', 'Identify the qualification and intended teaching level in the current advertisement. Compare required subject grades and any additional conditions with your result slip.'),
        ('Placement and employment are separate', 'Meeting course entry conditions does not guarantee a training place or a teaching job. Check current admission and professional registration requirements with the relevant institution and authority.'),
    ],
    'kuccps_application': [
        ('Before submitting a choice', 'Check the active application notice for eligible examination years, deadlines, fees and the correct portal. Compare the exact programme code and institution with your shortlist.'),
        ('After submitting', 'Keep the confirmation and follow the official notice for checking placement outcomes. If a revision window is announced, read its conditions before changing choices.'),
    ],
    'scholarships': [
        ('Verify a funding offer', 'Check the provider, eligibility criteria, deadline and application channel on the provider’s own website. Funding terms can change, so keep a copy of the current notice.'),
        ('Compare loans and scholarships', 'A loan may need repayment, while a scholarship has its own award conditions. Review the terms and required documents before sharing personal information or applying.'),
    ],
}

GUIDE_SOURCES = {
    'kuccps_check': PORTAL,
    'cluster_points': FAQ,
    'kcse_admission': KUCCPS,
    'diploma_courses': KUCCPS,
    'certificate_courses': KUCCPS,
    'artisan_courses': KUCCPS,
    'kmtc_courses': KMTC,
    'ttc_courses': KUCCPS,
    'kuccps_application': PORTAL,
    'scholarships': HEF,
}
