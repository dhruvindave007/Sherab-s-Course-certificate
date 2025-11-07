from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import render
from django.template import RequestContext
from django.templatetags.static import static
from .utils import render_mako_template

def render_valid_certificate(request):

    username = "demo_user"
    organization = "Org_name"
    course_name = "Test Course 1"

    signatories = [
        {
            "certificate": None,
            "id": 969449897,
            "name": "A very big name for a person 1",
            "organization": f"{organization}",
            "signature_image_path": "certificates/images/signature1.png",
            "title": "Title",
        },
        {
            "certificate": None,
            "id": 969449898,
            "name": "A very big name for a person 2",
            "organization": f"{organization}",
            "signature_image_path": "certificates/images/signature2.png",
            "title": "Title",
        },
        {
            "certificate": None,
            "id": 969449899,
            "name": "A very big name for a person 3",
            "organization": f"{organization}",
            "signature_image_path": "certificates/images/signature3.png",
            "title": "Title",
        },
    ]

    context = {
        'accomplishment_banner_congrats': 'Congratulations! This page summarizes what '
                                   'you accomplished. Show it off to family, '
                                   'friends, and colleagues in your social and '
                                   'professional networks.',
        'accomplishment_banner_opening': ', you earned a certificate!',
        'accomplishment_class_append': 'accomplishment-certificate',
        'accomplishment_copy_about': 'About Sherab Accomplishments',
        'accomplishment_copy_course_description': f'a course of study offered by '
                                                f'{organization}, an online learning '
                                                f'initiative of {organization}.',
        'accomplishment_copy_course_name': course_name,
        'accomplishment_copy_course_org': organization,
        'accomplishment_copy_description_full': 'successfully completed, received a '
                                                'passing grade, and was awarded this '
                                                'Sherab Honor Code Certificate of '
                                                'Completion in ',
        'accomplishment_copy_more_about': f"More about {username}'s accomplishment",
        'accomplishment_copy_name': username,
        'accomplishment_copy_username': username,
        'accomplishment_more_title': f"More Information About {username}'s Certificate:",
        'accomplishment_user_id': 705,
        'certificate_data': {'course_title': course_name,
                            'description': 'Description of the certificate',
                            'editing': False,
                            'id': 440582791,
                            'is_active': True,
                            'name': 'Name of the certificate',
                            'signatories': signatories,
                            'version': 1},
        'certificate_date_issued': 'October 16, 2025',
        'certificate_date_issued_title': 'Issued On:',
        'certificate_id_number': '61b62adb0e9b4ecf9bae1958421442b8',
        'certificate_id_number_title': 'Certificate ID Number',
        'certificate_info_description': 'Sherab acknowledges achievements through '
                                        'certificates, which are awarded for course '
                                        'activities that Sherab students complete.',
        'certificate_info_title': 'About Sherab Certificates',
        'certificate_title': 'Certificate of Achievement',
        'certificate_type': 'Honor Code',
        'certificate_type_description': 'An Honor Code certificate signifies that a '
                                        'learner has agreed to abide by the honor '
                                        'code established by Sherab and has completed '
                                        'all of the required tasks for this course '
                                        'under its guidelines.',
        'certificate_verify_description': 'Certificates issued by Sherab are signed '
                                        'by a gpg key so that they can be validated '
                                        'independently by anyone with the Sherab '
                                        'public key. For independent verification, '
                                        'Sherab uses what is called a "detached '
                                        'signature"&quot;".',
        'certificate_verify_title': 'How Sherab Validates Student Certificates',
        'certificate_verify_url': 'None61b62adb0e9b4ecf9bae1958421442b8None',
        'certificate_verify_urltext': 'Validate this certificate for yourself',
        'company_about_description': 'Sherab offers interactive online classes and '
                                    'MOOCs.',
        'company_about_title': 'About Sherab',
        'company_about_url': '/about',
        'company_about_urltext': 'Learn more about Sherab',
        'company_careers_urltext': 'Work at Sherab',
        'company_contact_urltext': 'Contact Sherab',
        'company_courselist_urltext': 'Learn with Sherab',
        'company_privacy_url': '/privacy',
        'company_privacy_urltext': 'Privacy Policy',
        'company_tos_url': '/tos_and_honor',
        'company_tos_urltext': 'Terms of Service & Honor Code',
        'company_verified_certificate_url': 'http://www.example.com/verified-certificate',
        'copyright_text': '&copy; 2025 Sherab. All rights reserved.',
        'course_id': 'course-v1:Org_name+CS001+2025_T1',
        'course_mode': 'honor',
        'course_number': 'CS001',
        'document_banner': 'Sherab acknowledges the following student accomplishment',
        'document_meta_description': 'This is a valid Sherab certificate for , who '
                                    'participated in Org_name CS001',
        'document_title': 'Org_name CS001 Certificate | Sherab',
        'facebook_app_id': None,
        'facebook_share_enabled': False,
        'facebook_share_text': None,
        'full_course_image_url': 'http://local.openedx.io:8000/asset-v1:Org_name+CS001+2025_T1+type@asset+block@test_course.jpg',
        'idv_enabled_for_certificates': False,
        'linked_in_url': None,
        'logo_src': static("images/logo.png"),
        'logo_subtitle': 'Certificate Validation',
        'logo_url': 'http://local.openedx.io:8000',
        'organization_logo': None,
        'organization_long_name': f'{organization}',
        'organization_short_name': f'{organization}',
        'platform_name': 'Your Platform Name Here',
        "settings": settings,
        'share_url': 'http://local.openedx.io:8000/certificates/61b62adb0e9b4ecf9bae1958421442b8',
        'twitter_share_enabled': False,
        'twitter_share_text': None,
        'twitter_url': '',
        "user": {"is_authenticated": True, "id": 1, "username": username},
        'user_language': 'en',
        'username': username
    }

    return render_mako_template(request, "certificates/valid.html", context)
