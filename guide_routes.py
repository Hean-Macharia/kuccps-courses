

from flask import render_template, url_for, Blueprint
from datetime import datetime

# Create a Blueprint for guides with a unique name
guides_blueprint = Blueprint('kuccps_guides', __name__)

@guides_blueprint.route('/')
def guides_index():
    """Main guides index page"""
    return render_template('guides/guides_index.html',
                         title='KUCCPS Course Guides for 2027 | KCSE Requirements and Planning',
                         meta_description='Plan for 2027 with guides to KCSE course requirements, cluster points, degree, diploma, KMTC, TVET and teacher-training options.',
                         canonical_url=url_for('kuccps_guides.guides_index', _external=True))

@guides_blueprint.route('/cluster-points-explained')
def cluster_points():
    """Guide: KUCCPS cluster points explained"""
    return render_template('guides/cluster_points.html',
                         title='KUCCPS Cluster Points for 2027 | Course Selection Guide',
                         meta_description='Understand weighted cluster points and programme cut-offs for 2027 planning. Compare past figures carefully and check current official information.',
                         canonical_url=url_for('kuccps_guides.cluster_points', _external=True),
                         current_year=datetime.now().year)

@guides_blueprint.route('/kcse-admission-requirements')
def kcse_admission():
    """Guide: KCSE grades and university admission"""
    return render_template('guides/kcse_admission.html',
                         title='KCSE Course Requirements for 2027 | University and College Guide',
                         meta_description='Learn how KCSE grades and subject requirements shape 2027 university and college course options in Kenya; verify current cycle notices.',
                         canonical_url=url_for('kuccps_guides.kcse_admission', _external=True),
                         current_year=datetime.now().year)

@guides_blueprint.route('/diploma-courses-kenya')
def diploma_courses():
    """Guide: Diploma courses in Kenya"""
    return render_template('guides/diploma_courses.html',
                         title='Diploma Courses in Kenya for 2027 | Entry Requirements',
                         meta_description='Explore Kenyan diploma pathways for 2027 planning and compare KCSE entry requirements by programme and institution.',
                         canonical_url=url_for('kuccps_guides.diploma_courses', _external=True),
                         current_year=datetime.now().year)

@guides_blueprint.route('/certificate-courses-requirements')
def certificate_courses():
    """Guide: Certificate courses requirements"""
    return render_template('guides/certificate_courses.html',
                         title='Certificate Courses in Kenya for 2027 | Entry Requirements',
                         meta_description='Explore certificate pathways for 2027 planning and compare published KCSE entry requirements for individual Kenyan programmes.',
                         canonical_url=url_for('kuccps_guides.certificate_courses', _external=True),
                         current_year=datetime.now().year)

@guides_blueprint.route('/kmtc-courses-admission')
def kmtc_courses():
    """Guide: KMTC courses admission"""
    return render_template('guides/kmtc_courses.html',
                         title='KMTC Courses for 2027 | Requirements and Application Guide',
                         meta_description='Review KMTC course options for 2027 planning and verify programme entry grades, campuses and current application steps.',
                         canonical_url=url_for('kuccps_guides.kmtc_courses', _external=True),
                         current_year=datetime.now().year)

@guides_blueprint.route('/artisan-courses-kenya')
def artisan_courses():
    """Guide: Artisan courses in Kenya"""
    return render_template('guides/artisan_courses.html',
                         title='Artisan Courses in Kenya for 2027 | Training and Entry Guide',
                         meta_description='Explore artisan and vocational pathways for 2027 planning and check the requirements published for each Kenyan programme.',
                         canonical_url=url_for('kuccps_guides.artisan_courses', _external=True),
                         current_year=datetime.now().year)

@guides_blueprint.route('/ttc-teacher-training-courses')
def ttc_courses():
    """Guide: TTC teacher training courses"""
    return render_template('guides/ttc_courses.html',
                         title='TTC Courses in Kenya for 2027 | Teacher Training Guide',
                         meta_description='Explore teacher-training pathways for 2027 planning and verify KCSE subject requirements and current placement guidance.',
                         canonical_url=url_for('kuccps_guides.ttc_courses', _external=True),
                         current_year=datetime.now().year)

@guides_blueprint.route('/kuccps-application-process')
def kuccps_application():
    """Guide: KUCCPS application process"""
    return render_template('guides/kuccps_application.html',
                         title='KUCCPS Application Process for 2027 | Student Guide',
                         meta_description='Prepare for 2027 course applications and verify the active KUCCPS cycle, application dates, fees and instructions in official notices.',
                         canonical_url=url_for('kuccps_guides.kuccps_application', _external=True),
                         current_year=datetime.now().year)

@guides_blueprint.route('/scholarships-opportunities')
def scholarships():
    """Guide: Scholarships opportunities"""
    return render_template('guides/scholarships.html',
                         title='Scholarships and Student Funding in Kenya for 2027',
                         meta_description='Explore scholarship and student funding options for 2027 planning, then verify current eligibility and deadlines with each provider.',
                         canonical_url=url_for('kuccps_guides.scholarships', _external=True),
                         current_year=datetime.now().year)

def register_guides(app):
    """Register the guides blueprint with the Flask app"""
    # Check if blueprint is already registered
    if 'kuccps_guides' not in app.blueprints:
        app.register_blueprint(guides_blueprint, url_prefix='/guides')
        print("✅ Guides blueprint registered successfully")
    else:
        print("⚠️ Guides blueprint already registered")
