from Clinic.views import menu


def get_clinic_context(request):
    return {'mainmenu': menu}