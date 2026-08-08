from django.shortcuts import render
from base.utils import findCoordinates, findWeatherInfo, findWeatherInterpretation, updateTimeFormat, getImageUrl


# Create your views here.
def WeatherDetails(request):
    details = []

    if request.method == "POST":
        tags = request.POST.get('tags')
        tags = tags.strip('][').split(',')
        for tag in tags:
            tag = eval(tag)
            city = tag['value']
            latitude , longitude, country = findCoordinates(city)
            if latitude:
                current_weather = findWeatherInfo(latitude, longitude)
                interpretation = findWeatherInterpretation(current_weather)
                current_weather['time'] =  updateTimeFormat(current_weather)
                current_weather['image_url'] = getImageUrl(current_weather)
                current_weather['interpretation'] = interpretation
                current_weather['city'] = city
                current_weather['country'] = country
                details.append(current_weather)               

    context = {"details": details}
    return render(request, 'main.html', context)
