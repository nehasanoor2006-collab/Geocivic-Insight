from django.shortcuts import render

def home(request):
    return render(request, 'home.html')


def result(request):
    lat = request.GET.get('lat')
    lon = request.GET.get('lon')

    # TEMP dummy data (later connect DB)
    mla = {
        'name': 'ABC',
        'constituency': 'Bangalore South',
        'photo': 'https://randomuser.me/api/portraits/men/1.jpg',
        'summary': 'Focused on roads and water supply'
    }

    mp = {
        'name': 'XYZ',
        'constituency': 'Bangalore',
        'photo': 'https://via.placeholder.com/300',
        'summary': 'Worked on infrastructure and digital services'
    }

    insights = "Major focus on infrastructure, less on healthcare"

    context = {
        'location': f"Lat: {lat}, Lon: {lon}",
        'mla': mla,
        'mp': mp,
        'insights': insights
    }

    return render(request, 'result.html', context)  