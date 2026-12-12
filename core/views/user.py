from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed


def user(request, userid):
    return HttpResponse(f"This is user {userid}")
