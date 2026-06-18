from math import asin, cos, radians, sin, sqrt

EARTH_RADIUS_MI = 3958.7613


def haversine_miles(lat1, lon1, lat2, lon2):
    phi1 = radians(lat1)
    phi2 = radians(lat2)
    dphi = radians(lat2 - lat1)
    dlambda = radians(lon2 - lon1)
    a = sin(dphi / 2) ** 2 + cos(phi1) * cos(phi2) * sin(dlambda / 2) ** 2
    return 2 * EARTH_RADIUS_MI * asin(sqrt(a))


driver = {
    "current": ("Dallas, TX", 32.7767, -96.7970),
    "home": ("San Antonio, TX", 29.4241, -98.4936),
    "min_rate": 2.00,
    "equipment": {"Hotshot", "Gooseneck", "Flatbed"},
    "capacity_lb": 14500,
}

loads = [
    ("L01", "Fort Worth", 32.7555, -97.3308, "Oklahoma City", 35.4676, -97.5164, "Van", 42000, 620),
    ("L02", "Houston", 29.7604, -95.3698, "Laredo", 27.5306, -99.4803, "Hotshot", 11500, 1600),
    ("L03", "Austin", 30.2672, -97.7431, "Corpus Christi", 27.8006, -97.3964, "Gooseneck", 14200, 1500),
    ("L04", "Plano", 33.0198, -96.6989, "Memphis", 35.1495, -90.0490, "Van", 38000, 1500),
    ("L05", "Waco", 31.5493, -97.1467, "San Antonio", 29.4241, -98.4936, "Flatbed", 9800, 640),
    ("L06", "Shreveport", 32.5252, -93.7502, "Atlanta", 33.7490, -84.3880, "Van", 46500, None),
    ("L07", "Tulsa", 36.1540, -95.9928, None, None, None, "Hotshot", 13400, 1100),
    ("L08", "Dallas", 32.7767, -96.7970, "McAllen", 26.2034, -98.2300, "Hotshot", 12600, 1700),
]


def score_load(load):
    load_id, origin, o_lat, o_lon, dest, d_lat, d_lon, trailer, weight, price = load
    if price is None:
        return None, "missing price"
    if dest is None or d_lat is None or d_lon is None:
        return None, "missing destination"
    if trailer not in driver["equipment"]:
        return None, "equipment mismatch"
    if weight > driver["capacity_lb"]:
        return None, "over capacity"

    _, cur_lat, cur_lon = driver["current"]
    _, home_lat, home_lon = driver["home"]
    deadhead_to_origin = haversine_miles(cur_lat, cur_lon, o_lat, o_lon)
    loaded_miles = haversine_miles(o_lat, o_lon, d_lat, d_lon)
    deadhead_home = haversine_miles(d_lat, d_lon, home_lat, home_lon)
    total_miles = deadhead_to_origin + loaded_miles + deadhead_home
    effective_rate = price / total_miles

    if effective_rate <= driver["min_rate"]:
        return None, "below minimum effective rate"

    return {
        "load_id": load_id,
        "origin": origin,
        "destination": dest,
        "trailer": trailer,
        "weight": weight,
        "price": price,
        "deadhead_to_origin": deadhead_to_origin,
        "loaded_miles": loaded_miles,
        "deadhead_home": deadhead_home,
        "total_miles": total_miles,
        "effective_rate": effective_rate,
    }, None


eligible = []
rejected = []
for load in loads:
    scored, reason = score_load(load)
    if scored:
        eligible.append(scored)
    else:
        rejected.append((load[0], reason))

eligible.sort(key=lambda row: row["effective_rate"], reverse=True)

print("Top 3 eligible loads")
for rank, row in enumerate(eligible[:3], start=1):
    print(f"{rank}. {row['load_id']} - ${row['effective_rate']:.3f}/mi")

print("\nRejected")
for load_id, reason in rejected:
    print(f"{load_id}: {reason}")

