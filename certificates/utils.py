import os
from django.conf import settings
from django.http import HttpResponse
from mako.lookup import TemplateLookup
from mako import exceptions, runtime
from django.template import RequestContext

# Optional: make missing variables render as empty string (instead of crashing)
runtime.UNDEFINED = ''

# Path where your Mako templates are stored
MAKO_TEMPLATES_DIRS = [
    os.path.join(settings.BASE_DIR, 'certificates', 'templates'),
]

# Configure Mako lookup
MAKO_LOOKUP = TemplateLookup(
    directories=MAKO_TEMPLATES_DIRS,
    input_encoding='utf-8',
    output_encoding='utf-8',
    default_filters=['decode.utf8'],
    encoding_errors='replace',
)

def render_mako_template(request, template_name, context):
    """
    Render a Mako template and return an HttpResponse.
    Prints a detailed HTML error if rendering fails.
    """
    try:
        # ensure request.user is available
        context = {**context, 'user': request.user}

        template = MAKO_LOOKUP.get_template(template_name)
        return HttpResponse(template.render(**context))
    except Exception:
        html = exceptions.html_error_template().render()
        return HttpResponse(html)
