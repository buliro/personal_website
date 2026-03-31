from django.conf import settings


def _serialize_csp_directives(directives):
    parts = []
    for directive, values in directives.items():
        if values:
            parts.append(f"{directive} {' '.join(values)}")
        else:
            parts.append(directive)
    return '; '.join(parts)


class AdminCSPMiddleware:
    """
    Relax CSP only for Django admin pages so CKEditor can initialize and
    synchronize its content back to the form field on submit.
    """

    def __init__(self, get_response):
        self.get_response = get_response
        self.admin_prefix = getattr(settings, 'ADMIN_CSP_PATH_PREFIX', '/webmaster-palace/')
        self.admin_policy = getattr(settings, 'ADMIN_CONTENT_SECURITY_POLICY', None)
        self.admin_policy_header = (
            _serialize_csp_directives(self.admin_policy.get('DIRECTIVES', {}))
            if self.admin_policy else None
        )
        self.report_only = self.admin_policy.get('REPORT_ONLY', False) if self.admin_policy else False

    def __call__(self, request):
        response = self.get_response(request)

        if self.admin_policy_header and request.path.startswith(self.admin_prefix):
            response['Content-Security-Policy'] = self.admin_policy_header
            if self.report_only:
                response['Content-Security-Policy-Report-Only'] = self.admin_policy_header
            elif 'Content-Security-Policy-Report-Only' in response:
                del response['Content-Security-Policy-Report-Only']

        return response
