---------------------------------------------------------------------------
KeyError                                  Traceback (most recent call last)
<ipython-input-1-4ac5154549e5> in <cell line: 0>()
    318 
    319 if __name__ == "__main__":
--> 320     main()

<ipython-input-1-4ac5154549e5> in main()
    294             for city in route_cities:
    295                 jaipur_distance = haversine_distance(cities_data["Jaipur"][0], cities_data["Jaipur"][1], cities_data[city][0], cities_data[city][1])
--> 296                 dest_distance = haversine_distance(cities_data[search_city][0], cities_data["search_city"][1], cities_data[city][0], cities_data[city][1])
    297                 print(f"  {city}: Distance from Jaipur - {jaipur_distance:.2f} km, Distance from {search_city} - {dest_distance:.2f} km")
    298         else:

KeyError: 'search_city'