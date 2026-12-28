"""Editorial guidance. Review against the linked official sources when cycles change."""

SUPPORT_EMAIL = 'info@studentsplacement.co.ke'

# Keep these answers shared between the homepage, dedicated FAQ page, and
# FAQPage structured data so indexed copy matches the visible content.
PUBLIC_FAQS = [
    {'question': 'What courses can I qualify for with my KCSE grades?', 'answer': 'Choose a pathway and enter your KCSE mean grade and requested subject grades. KUCCPS Courses Checker compares them with available programme records and shows matches to explore. A match is guidance, not an offer of admission or placement.'},
    {'question': 'How do I check course eligibility?', 'answer': 'Select degree, diploma, certificate, KMTC, artisan or teacher training, enter the grades shown on your KCSE result slip, then review the matching programmes and their listed requirements.'},
    {'question': 'What does a course checker match mean?', 'answer': 'A match means the grades you entered meet the requirements recorded for that programme in the checker’s catalogue. It is a starting point for comparing options, not an admission offer or official KUCCPS placement decision. Confirm the latest requirements with the institution and KUCCPS.'},
    {'question': 'Why choose KUCCPS Courses Checker?', 'answer': 'It gives students one place to compare KCSE grades with available programme records across several study pathways. It is an independent guide and does not submit applications or make official placement decisions.'},
    {'question': 'Does a course match guarantee KUCCPS placement or admission?', 'answer': 'No. KUCCPS Courses Checker is an independent guidance service. Official placement is competitive and depends on applicant qualifications, programme capacity and the active placement cycle. Institutions and KUCCPS make official decisions.'},
    {'question': 'Why do entry requirements differ between courses?', 'answer': 'Requirements can differ by programme, institution and intake. Check the subject requirements shown for each course and confirm current details with the institution and the official KUCCPS Student Portal.'},
    {'question': 'What is the difference between weighted cluster points and cut-off points?', 'answer': 'KUCCPS describes weighted cluster points as a candidate’s performance in the four cluster subjects required for a degree programme, compared with the strongest candidates in that KCSE examination year. A cut-off point is the weighted cluster score of the last competitively placed student for that programme.'},
    {'question': 'Can I calculate my official KUCCPS cluster points myself?', 'answer': 'KUCCPS advises applicants to use the points calculated in the official Student Portal. The calculation uses KCSE performance data, including performance indices that individual candidates are not given, so a manual estimate may be inaccurate.'},
    {'question': 'How many subjects are used for KUCCPS cluster points?', 'answer': 'KUCCPS says its placement calculations consider a candidate’s seven best KCSE subjects. For a degree programme, weighted cluster points use the four subjects required for that programme. Check the official programme listing for its subject combination.'},
    {'question': 'Where can I confirm official subject requirements?', 'answer': 'Search the official KUCCPS Student Portal programme list and read the current admission notice from the institution. KUCCPS Courses Checker is an independent guide and its catalogue may not reflect every intake update.'},
    {'question': 'If I meet a course’s minimum grades, will I get placed?', 'answer': 'Meeting minimum requirements can make you eligible to apply, but it does not guarantee placement. Placement depends on competition, applicants’ qualifications and the number of available places.'},
    {'question': 'Can candidates from earlier KCSE years apply?', 'answer': 'Eligibility for candidates from earlier years depends on the programme and the active placement cycle. Check the current official KUCCPS application notice and the institution’s requirements before applying.'},
    {'question': 'What is the general KCSE minimum grade for degree, diploma, certificate and artisan placement?', 'answer': 'KUCCPS lists general minimums of C+ for degree, C and C- for diploma/Level 6, D+ and D for certificate/Level 5, and D- and E for artisan/Level 4. These are broad placement thresholds; each programme may require specific subjects or higher grades, so check the current programme listing.'},
    {'question': 'How many course choices can I apply for through KUCCPS?', 'answer': 'KUCCPS’s published FAQ says applicants may choose up to six degree programmes and up to four diploma, certificate or artisan programmes. Confirm the choice limits in the active application cycle before submitting.'},
    {'question': 'Where can I search the official KUCCPS programme list?', 'answer': 'Use the KUCCPS Student Portal programme search to check official programme names, institutions and published entry requirements. KUCCPS Courses Checker provides an independent comparison tool.'},
    {'question': 'How do I check my official placement status?', 'answer': 'Sign in to the current KUCCPS Student Portal to view placement information. This website does not submit applications or retrieve official placement decisions.'},
    {'question': 'What does KUCCPS do?', 'answer': 'The Kenya Universities and Colleges Central Placement Service coordinates placement to universities, colleges and other higher-learning institutions in Kenya. KUCCPS Courses Checker is independent; it does not submit applications or make official placement decisions.'},
]

GUIDES = {
    'kuccps_check': {
        'title': 'How to Check KUCCPS Courses for 2027 with KCSE Grades',
        'summary': 'Plan for 2027 by checking KUCCPS course options with KCSE grades, comparing programme requirements and preparing a shortlist.',
        'route': 'guide_kuccps_check',
        'sections': [
            ('Start with your results', 'Have your KCSE mean grade and individual subject grades ready. For a degree assessment, use the weighted information requested by the checker. Keep your index number and email available if you decide to unlock results.'),
            ('Choose a pathway', 'Choose Degree, Diploma, KMTC, Certificate, Artisan or Teacher Training. Enter the grades requested on that page and review them before submitting. The checker compares your inputs with its catalogue.'),
            ('Read the results carefully', 'Look at the institution and the requirements listed for each programme. KUCCPS Courses Checker provides independent guidance and does not submit an application or guarantee placement. Confirm the current programme listing before applying.'),
        ],
        'links': [('Open Degree checker', '/degree'), ('KCSE requirements guide', '/guides/kcse-admission-requirements')],
        'sources': [('KUCCPS placement information', 'https://kuccps.ac.ke/Placem'), ('Official KUCCPS programme search', 'https://students.kuccps.ac.ke/programmes/search/')],
    },
    'cluster_points': {
        'title': 'KUCCPS Cluster Points for 2027: Cut-Offs Explained',
        'summary': 'Understand weighted cluster points and past course cut-offs for 2027 planning; a previous cut-off does not guarantee placement.',
        'route': 'guide_cluster_points',
        'sections': [
            ('Weighted cluster points', 'KUCCPS describes weighted cluster points as performance in the four subjects required for a degree programme, relative to candidates in the examination year. Different programmes can use different subject combinations. Use the figures computed by KUCCPS for your own results.'),
            ('Programme cut-off points', 'The cut-off is the weighted cluster points of the last competitively placed applicant for a programme. It can differ by institution and placement cycle. A previous cut-off is useful for comparison and does not guarantee a place.'),
            ('Using the checker', 'Enter the figures requested on the Degree page together with your subject grades. KUCCPS Courses Checker does not calculate official weighted points. Check programme requirements and current notices with KUCCPS.'),
        ],
        'links': [('Open Degree checker', '/degree'), ('KCSE requirements guide', '/guides/kcse-admission-requirements')],
        'sources': [('KUCCPS frequently asked questions', 'https://kuccps.ac.ke/frequently-asked-questions'), ('Official KUCCPS programme search', 'https://students.kuccps.ac.ke/programmes/search/')],
    },
    'kcse_admission': {
        'title': 'KCSE Grade Requirements for 2027 University and College Courses',
        'summary': 'Compare KCSE mean grades and subject requirements for 2027 course planning across Kenyan university and college pathways.',
        'route': 'guide_kcse_admission',
        'sections': [
            ('Mean grade and subject grades', 'For direct KCSE entry to degree programmes, C+ is the usual minimum mean grade. Individual programmes may require particular subjects at higher grades. Other entry routes can have different requirements.'),
            ('Compare the exact programme', 'Find the programme and institution in the current listing. Read each subject requirement and any alternatives carefully. A mean grade alone does not establish eligibility for every course.'),
            ('Meeting requirements and placement', 'Meeting minimum requirements allows consideration where the relevant cycle permits it. Placement is competitive and depends on available places and other applicants. Explore other pathways if a programme does not match your grades.'),
        ],
        'links': [('Open Degree checker', '/degree'), ('Explore diploma courses', '/diploma')],
        'sources': [('KUCCPS placement information', 'https://kuccps.ac.ke/Placem')],
    },
    'diploma_courses': {
        'title': 'Diploma Courses in Kenya for 2027: KCSE Requirements',
        'summary': 'Explore diploma courses for 2027 planning, compare KCSE subject requirements and check programme details before choosing a college.',
        'route': 'guide_diploma_courses',
        'sections': [
            ('Check the programme', 'Diploma requirements vary by field and institution. Find the exact programme code and check its minimum mean grade and subject grades in the current listing. Do not assume all diplomas use the same requirements.'),
            ('Compare training options', 'Ask the institution about the campus, duration, assessment, fees and awarding body. Progression to a degree depends on the receiving institution and programme.'),
            ('Plan your next step', 'Use the Diploma checker to compare your KCSE grades with catalogue records. Confirm availability and the applicable application route before submitting a choice.'),
        ],
        'links': [('Open Diploma checker', '/diploma'), ('Explore funding guidance', '/guides/scholarships-opportunities')],
        'sources': [('KUCCPS placement information', 'https://kuccps.ac.ke/Placem'), ('Official KUCCPS programme search', 'https://students.kuccps.ac.ke/programmes/search/')],
    },
    'certificate_courses': {
        'title': 'Certificate Courses in Kenya for 2027: Entry Requirements',
        'summary': 'Explore certificate courses for 2027 planning and learn how to compare KCSE grades, subject requirements and awarding bodies.',
        'route': 'guide_certificate_courses',
        'sections': [
            ('Read the requirements', 'Check the minimum mean grade and any subject conditions for the exact certificate programme. Requirements and available courses can differ between institutions and intakes.'),
            ('Check recognition', 'Ask who awards the qualification, how assessment is conducted and whether the institution offers progression options. A certificate does not automatically guarantee entry to a diploma.'),
            ('Explore your options', 'Enter your grades in the Certificate checker to compare available catalogue records. Confirm the current application process with the institution or the relevant placement notice.'),
        ],
        'links': [('Open Certificate checker', '/certificate'), ('Explore artisan courses', '/artisan')],
        'sources': [('KUCCPS placement information', 'https://kuccps.ac.ke/Placem'), ('Official KUCCPS programme search', 'https://students.kuccps.ac.ke/programmes/search/')],
    },
    'artisan_courses': {
        'title': 'Artisan Courses in Kenya for 2027: Vocational Training',
        'summary': 'Compare artisan and vocational options for 2027 planning, including entry conditions, practical assessment and progression.',
        'route': 'guide_artisan_courses',
        'sections': [
            ('Find the right training', 'Artisan programmes focus on practical skills. Check the exact trade, institution, campus and published entry requirements. Similar course names may lead to different qualifications.'),
            ('Ask about the qualification', 'Confirm the awarding and examining body, practical facilities, assessment arrangements and fees with the training institution. Ask about progression to further training.'),
            ('Compare options', 'Use the Artisan checker to compare your grades with available records. Verify the current intake and application route before making a commitment.'),
        ],
        'links': [('Open Artisan checker', '/artisan'), ('Explore certificate courses', '/certificate')],
        'sources': [('KUCCPS placement information', 'https://kuccps.ac.ke/Placem'), ('Official KUCCPS programme search', 'https://students.kuccps.ac.ke/programmes/search/')],
    },
    'kmtc_courses': {
        'title': 'KMTC Courses for 2027: KCSE Requirements and Admission',
        'summary': 'Explore KMTC courses for 2027 planning and verify programme-specific KCSE grades, campuses and current application instructions.',
        'route': 'guide_kmtc_courses',
        'sections': [
            ('Programme-specific requirements', 'KMTC offers programmes at different levels with different entry conditions. Read the current course advertisement for the required mean grade and relevant subjects. Do not transfer requirements from one health programme to another.'),
            ('Campus and intake', 'Availability can vary by campus and intake. Check the current KMTC advertisement and the applicable placement notice for the programme you want.'),
            ('Compare your results', 'Use the KMTC checker to compare your grades with the available catalogue. The institution and placement authority determine admission through the applicable process.'),
        ],
        'links': [('Open KMTC checker', '/kmtc'), ('Read KCSE requirements', '/guides/kcse-admission-requirements')],
        'sources': [('KMTC academic programmes', 'https://kmtc.ac.ke/study/academic-programmes')],
    },
    'ttc_courses': {
        'title': 'TTC Courses for 2027: Teacher Training in Kenya',
        'summary': 'Compare teacher training college courses for 2027 planning and check KCSE subject grades and programme-specific conditions.',
        'route': 'guide_ttc_courses',
        'sections': [
            ('Identify the programme', 'Teacher-education pathways can prepare students for different teaching roles. Check the exact qualification, institution and subject requirements in the current programme listing.'),
            ('Check the training arrangements', 'Ask the college about teaching practice, duration, fees and assessment. Verify current professional registration requirements with the relevant authority.'),
            ('Compare your grades', 'Use the Teacher Training checker to review catalogue matches. Admission, placement and employment each have their own conditions.'),
        ],
        'links': [('Open Teacher Training checker', '/ttc'), ('Read KCSE requirements', '/guides/kcse-admission-requirements')],
        'sources': [('KUCCPS placement information', 'https://kuccps.ac.ke/Placem'), ('Official KUCCPS programme search', 'https://students.kuccps.ac.ke/programmes/search/')],
    },
    'kuccps_application': {
        'title': 'KUCCPS Application Process for 2027: Student Planning Guide',
        'summary': 'Prepare course choices for 2027 and check the official KUCCPS notice for the active cycle, dates, fees and application instructions.',
        'route': 'guide_kuccps_application',
        'sections': [
            ('Check the active cycle', 'Read the current KUCCPS notice for eligible examination years, opening and closing dates, fees and instructions. These can change between cycles.'),
            ('Prepare your choices', 'Compare programme codes, institutions, subject requirements and any relevant weighted points. Keep your details private and use the application channel specified in the current notice.'),
            ('Keep your confirmation', 'Save the confirmation and follow the official instructions for checking placement. KUCCPS Courses Checker helps you explore eligibility and cannot submit choices or confirm placement.'),
        ],
        'links': [('How to check courses', '/guides/how-to-check-kuccps-courses-2027'), ('Browse all guides', '/guides')],
        'sources': [('KUCCPS placement information', 'https://kuccps.ac.ke/Placem'), ('Official KUCCPS programme search', 'https://students.kuccps.ac.ke/programmes/search/')],
    },
    'scholarships': {
        'title': 'Scholarships and Student Funding in Kenya for 2027',
        'summary': 'Explore funding options for 2027 study planning and verify scholarship, HELB and Higher Education Financing eligibility with providers.',
        'route': 'guide_scholarships',
        'sections': [
            ('Scholarships and loans', 'A scholarship and a student loan are different forms of support. Funding depends on the provider’s conditions and assessment. KUCCPS Courses Checker does not award funding or guarantee a loan.'),
            ('Check the official funding provider', 'For government higher-education funding, review the Higher Education Financing portal and the HELB application guide. Check whether the window is open and which documents are required for your circumstances.'),
            ('Apply safely', 'Use the provider’s official channel and keep the confirmation. HELB says it does not charge a fee to access the loan application. Never share passwords or one-time codes with intermediaries.'),
        ],
        'links': [('Browse all guides', '/guides'), ('Contact KUCCPS Courses Checker', '/contact')],
        'sources': [('Higher Education Financing', 'https://www.hef.co.ke/'), ('HEF application guide', 'https://portal.hef.co.ke/auth/index/application_guide')],
    },
}
